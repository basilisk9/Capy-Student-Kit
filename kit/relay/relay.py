#!/usr/bin/env python3
"""Jarvis relay: Telegram <-> Capy API bridge using long polling (no public URL).

Telegram message -> Capy thread (created on first message, reused after) -> poll
the transcript until the turn settles -> send the assistant reply back to Telegram.
Photos/documents are downloaded from Telegram, uploaded to Capy via POST /files,
and attached to the message so the Capy agent can read them.

Run:  python relay.py          (normal loop)
      python relay.py --check  (verify config, Telegram bot, and Capy key)
"""
from __future__ import annotations

import json
import mimetypes
import os
import pathlib
import sys
import time
import traceback
import uuid
from typing import Any, Dict, List, Optional, Tuple

import requests

HERE = pathlib.Path(__file__).resolve().parent
STATE_PATH = HERE / "state.json"
LOG_PATH = HERE / "relay.log"


def log(msg: str) -> None:
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
    print(line, flush=True)
    try:
        with LOG_PATH.open("a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


def load_dotenv(path: pathlib.Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = val


class Config:
    def __init__(self) -> None:
        self.tg_token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
        self.allowed_user = os.environ.get("ALLOWED_TELEGRAM_USER_ID", "").strip()
        self.capy_key = os.environ.get("CAPY_API_KEY", "").strip()
        self.capy_api = os.environ.get("CAPY_API_BASE", "https://api.capy.ai/api/v1").rstrip("/")
        self.project_id = os.environ.get("CAPY_PROJECT_ID", "").strip()
        self.captain_id = os.environ.get("CAPY_CAPTAIN_ID", "").strip()
        self.model_id = os.environ.get("CAPY_MODEL_ID", "").strip()
        self.device_id = os.environ.get("CAPY_DEVICE_ID", "").strip()
        self.device_root = os.environ.get("CAPY_DEVICE_WORKSPACE_ROOT", "").strip()
        self.device_kind = os.environ.get("CAPY_DEVICE_WORKSPACE_KIND", "linked").strip() or "linked"
        self.delivery = os.environ.get("JARVIS_DELIVERY", "interrupt").strip() or "interrupt"
        self.timeout = int(os.environ.get("JARVIS_TURN_TIMEOUT", "600"))
        self.state_path = pathlib.Path(os.environ.get("JARVIS_STATE", str(STATE_PATH)))

    def validate(self) -> List[str]:
        problems: List[str] = []
        if not self.tg_token:
            problems.append("TELEGRAM_BOT_TOKEN is missing (get one from @BotFather)")
        if not self.capy_key:
            problems.append("CAPY_API_KEY is missing (capy.ai -> Settings -> API)")
        if self.device_id and not self.device_root:
            problems.append("CAPY_DEVICE_WORKSPACE_ROOT is required when CAPY_DEVICE_ID is set")
        if self.delivery not in ("interrupt", "steer", "queue"):
            problems.append("JARVIS_DELIVERY must be interrupt, steer, or queue")
        return problems

    def capy_headers(self) -> Dict[str, str]:
        return {"Authorization": f"Bearer {self.capy_key}", "Content-Type": "application/json"}

    def tg_base(self) -> str:
        return f"https://api.telegram.org/bot{self.tg_token}"


class RelayError(RuntimeError):
    pass


def _capy_error(resp: requests.Response) -> str:
    try:
        body = resp.json()
    except ValueError:
        return f"HTTP {resp.status_code}: {resp.text[:300]}"
    tag = body.get("_tag") or body.get("error") or ""
    msg = body.get("message") or ""
    detail = f"{tag} {msg}".strip()
    if resp.status_code == 402:
        detail += " (connect a Claude/Codex subscription or API key in Settings -> Models, or add a plan/balance)"
    elif resp.status_code == 401:
        detail += " (check CAPY_API_KEY)"
    return f"HTTP {resp.status_code}: {detail or body}"


def capy_create_thread(cfg: Config, text: str, files: Optional[List[Dict[str, str]]] = None) -> str:
    body: Dict[str, Any] = {
        "requestId": str(uuid.uuid4()),
        "message": text,
        "title": "Jarvis (Telegram)",
    }
    if cfg.project_id:
        body["projectId"] = cfg.project_id
    if cfg.captain_id:
        body["captainId"] = cfg.captain_id
    if cfg.model_id:
        body["model"] = {"modelId": cfg.model_id}
    if cfg.device_id and cfg.device_root:
        body["device"] = {
            "deviceId": cfg.device_id,
            "workspace": {"kind": cfg.device_kind, "root": cfg.device_root},
        }
    resp = requests.post(f"{cfg.capy_api}/threads", headers=cfg.capy_headers(), json=body, timeout=60)
    if resp.status_code != 200:
        raise RelayError(f"create thread failed: {_capy_error(resp)}")
    thread_id = resp.json().get("id")
    if not thread_id:
        raise RelayError(f"create thread returned no id: {resp.text[:300]}")
    if files:
        # POST /threads has no file field, so attach the uploads right after the opening message.
        names = ", ".join(f["name"] for f in files)
        capy_send_message(
            cfg,
            thread_id,
            f"Attached file(s) for my previous message: {names}",
            files,
            delivery="steer",
        )
    return thread_id


def capy_send_message(
    cfg: Config,
    thread_id: str,
    text: str,
    files: Optional[List[Dict[str, str]]] = None,
    delivery: Optional[str] = None,
) -> bool:
    """Send a message. Returns False if the thread no longer exists (404)."""
    body: Dict[str, Any] = {"text": text, "delivery": delivery or cfg.delivery}
    if files:
        body["files"] = files
    resp = requests.post(
        f"{cfg.capy_api}/threads/{thread_id}/message",
        headers=cfg.capy_headers(),
        json=body,
        timeout=60,
    )
    if resp.status_code == 404:
        return False
    if resp.status_code != 200:
        raise RelayError(f"send message failed: {_capy_error(resp)}")
    return True


def capy_get_thread(cfg: Config, thread_id: str) -> Optional[Dict[str, Any]]:
    resp = requests.get(f"{cfg.capy_api}/threads/{thread_id}", headers=cfg.capy_headers(), timeout=30)
    if resp.status_code == 404:
        return None
    if resp.status_code != 200:
        raise RelayError(f"get thread failed: {_capy_error(resp)}")
    return resp.json()


def capy_get_messages(cfg: Config, thread_id: str, after: Optional[str] = None) -> Dict[str, Any]:
    params: Dict[str, Any] = {"limit": 200}
    if after:
        params["after"] = after
    resp = requests.get(
        f"{cfg.capy_api}/threads/{thread_id}/messages",
        headers=cfg.capy_headers(),
        params=params,
        timeout=30,
    )
    if resp.status_code == 404:
        return {"items": [], "cursor": None, "gone": True}
    if resp.status_code != 200:
        raise RelayError(f"get messages failed: {_capy_error(resp)}")
    return resp.json()


def capy_upload_file(cfg: Config, name: str, data: bytes, media_type: str) -> str:
    declared = {
        "files": [{"name": name, "mediaType": media_type, "sizeBytes": len(data)}]
    }
    resp = requests.post(
        f"{cfg.capy_api}/files",
        headers=cfg.capy_headers(),
        json=declared,
        timeout=60,
    )
    if resp.status_code != 200:
        raise RelayError(f"declare upload failed: {_capy_error(resp)}")
    targets = resp.json().get("targets") or []
    if not targets:
        raise RelayError(f"no upload target returned: {resp.text[:300]}")
    target = targets[0]
    put = requests.put(
        target["url"],
        data=data,
        headers={"Content-Type": media_type, "Content-Length": str(len(data))},
        timeout=120,
    )
    if put.status_code not in (200, 201, 204):
        raise RelayError(f"file PUT failed: HTTP {put.status_code}: {put.text[:200]}")
    return target["fileId"]


def tg_call(cfg: Config, method: str, timeout: int = 30, **params: Any) -> Dict[str, Any]:
    resp = requests.post(f"{cfg.tg_base()}/{method}", json=params, timeout=timeout)
    try:
        body = resp.json()
    except ValueError:
        raise RelayError(f"Telegram {method} HTTP {resp.status_code}: {resp.text[:200]}")
    if not body.get("ok"):
        raise RelayError(f"Telegram {method} failed: {body.get('description') or body}")
    return body.get("result")


def tg_send_text(cfg: Config, chat_id: int, text: str) -> None:
    for chunk in chunk_text(text, 3900):
        tg_call(cfg, "sendMessage", chat_id=chat_id, text=chunk, disable_web_page_preview=True)


def tg_typing(cfg: Config, chat_id: int) -> None:
    try:
        tg_call(cfg, "sendChatAction", chat_id=chat_id, action="typing")
    except Exception:
        pass


def tg_download_file(cfg: Config, file_id: str) -> Tuple[bytes, str, str]:
    info = tg_call(cfg, "getFile", file_id=file_id)
    file_path = info.get("file_path") or ""
    name = pathlib.PurePosixPath(file_path).name or "telegram-file"
    media_type = mimetypes.guess_type(name)[0] or "application/octet-stream"
    url = f"https://api.telegram.org/file/bot{cfg.tg_token}/{file_path}"
    resp = requests.get(url, timeout=120)
    if resp.status_code != 200:
        raise RelayError(f"Telegram file download failed: HTTP {resp.status_code}")
    return resp.content, name, media_type


def chunk_text(text: str, limit: int = 3900) -> List[str]:
    text = text.strip()
    if not text:
        return []
    if len(text) <= limit:
        return [text]
    chunks: List[str] = []
    current = ""
    for para in text.split("\n\n"):
        candidate = para if not current else current + "\n\n" + para
        if len(candidate) <= limit:
            current = candidate
            continue
        if current:
            chunks.append(current)
        while len(para) > limit:
            cut = para.rfind("\n", 0, limit)
            if cut <= 0:
                cut = para.rfind(" ", 0, limit)
            if cut <= 0:
                cut = limit
            chunks.append(para[:cut])
            para = para[cut:].lstrip()
        current = para
    if current:
        chunks.append(current)
    return chunks


def load_state(path: pathlib.Path) -> Dict[str, Any]:
    if not path.exists():
        return {"chats": {}}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and isinstance(data.get("chats"), dict):
            return data
    except (ValueError, OSError):
        pass
    return {"chats": {}}


def save_state(path: pathlib.Path, state: Dict[str, Any]) -> None:
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2), encoding="utf-8")
    tmp.replace(path)


def chat_state(state: Dict[str, Any], chat_id: int) -> Dict[str, Any]:
    chats = state.setdefault("chats", {})
    entry = chats.setdefault(str(chat_id), {"thread_id": None, "cursor": None, "seen": []})
    entry.setdefault("cursor", None)
    entry.setdefault("seen", [])
    return entry


def collect_new_assistant(cfg: Config, chat: Dict[str, Any], thread_id: str) -> List[str]:
    """Read new transcript entries after the stored cursor; return unseen assistant texts."""
    page = capy_get_messages(cfg, thread_id, after=chat.get("cursor"))
    texts: List[str] = []
    old_seen = set(chat.get("seen", []))
    seen = set(old_seen)
    for item in page.get("items") or []:
        item_id = item.get("id")
        if item_id:
            seen.add(item_id)
        if item.get("source") == "assistant":
            text = (item.get("text") or "").strip()
            if text and item_id not in old_seen:
                texts.append(text)
    if page.get("cursor"):
        chat["cursor"] = page["cursor"]
    chat["seen"] = list(seen)[-400:]
    return texts


def drain_pending(cfg: Config, chat_id: int, chat: Dict[str, Any], state: Dict[str, Any]) -> None:
    """Send any assistant text that committed after the last reply we forwarded."""
    thread_id = chat.get("thread_id")
    if not thread_id:
        return
    texts = collect_new_assistant(cfg, chat, thread_id)
    save_state(cfg.state_path, state)
    if texts:
        tg_send_text(cfg, chat_id, "\n\n".join(texts))


def wait_for_reply(cfg: Config, chat_id: int, chat: Dict[str, Any], state: Dict[str, Any]) -> None:
    thread_id = chat["thread_id"]
    deadline = time.time() + cfg.timeout
    collected: List[str] = []
    last_typing = 0.0
    failed = False
    while time.time() < deadline:
        thread = capy_get_thread(cfg, thread_id)
        if thread is None:
            chat["thread_id"] = None
            save_state(cfg.state_path, state)
            tg_send_text(cfg, chat_id, "That Jarvis thread disappeared in Capy; send a message again and I'll start a new one.")
            return
        status = thread.get("status")
        collected.extend(collect_new_assistant(cfg, chat, thread_id))
        save_state(cfg.state_path, state)
        if time.time() - last_typing > 4:
            tg_typing(cfg, chat_id)
            last_typing = time.time()
        if status == "failed":
            failed = True
            break
        if status == "idle":
            break
        if status == "waiting" and collected:
            break
        time.sleep(1.5)
    collected.extend(collect_new_assistant(cfg, chat, thread_id))
    save_state(cfg.state_path, state)
    if collected:
        reply = "\n\n".join(collected)
        if failed:
            reply += "\n\n(Jarvis run failed — open Capy to see how far it got.)"
        tg_send_text(cfg, chat_id, reply)
    elif failed:
        tg_send_text(cfg, chat_id, "Jarvis run failed in Capy. Check the thread in the Capy app.")
    elif time.time() >= deadline:
        tg_send_text(cfg, chat_id, "Still working in Capy — I'll forward the rest with your next message, or open the thread in the app.")
    else:
        tg_send_text(cfg, chat_id, "Jarvis finished without a text reply. Open the thread in Capy to see the result.")


HELP_TEXT = (
    "Jarvis is connected to Capy.\n"
    "• Text me anything: homework (photos work), SAT drills, deadlines, drafts, research.\n"
    "• /new — start a fresh thread\n"
    "• /status — show the current thread and its status\n"
    "• /help — this message\n"
    "I draft; I never send, submit, or pay without your explicit OK."
)


def attachments_from_message(cfg: Config, message: Dict[str, Any]) -> List[Dict[str, str]]:
    items: List[Tuple[str, Optional[str]]] = []  # (file_id, forced_name)
    photos = message.get("photo") or []
    if photos:
        items.append((photos[-1]["file_id"], None))
    if message.get("document"):
        items.append((message["document"]["file_id"], message["document"].get("file_name")))
    if message.get("audio"):
        items.append((message["audio"]["file_id"], message["audio"].get("file_name")))
    if message.get("voice"):
        items.append((message["voice"]["file_id"], None))
    uploaded: List[Dict[str, str]] = []
    for file_id, forced_name in items:
        data, name, media_type = tg_download_file(cfg, file_id)
        if forced_name:
            name = forced_name
        elif message.get("voice"):
            name = "voice-note.ogg"
            media_type = "audio/ogg"
        file_id_capy = capy_upload_file(cfg, name, data, media_type)
        uploaded.append({"fileId": file_id_capy, "name": name})
    return uploaded


def handle_command(cfg: Config, chat_id: int, text: str, chat: Dict[str, Any], state: Dict[str, Any]) -> bool:
    cmd = text.split()[0].split("@")[0].lower()
    if cmd in ("/start", "/help"):
        tg_send_text(cfg, chat_id, HELP_TEXT)
        return True
    if cmd == "/new":
        chat["thread_id"] = None
        chat["cursor"] = None
        chat["seen"] = []
        save_state(cfg.state_path, state)
        tg_send_text(cfg, chat_id, "Starting a fresh Jarvis thread with your next message.")
        return True
    if cmd == "/status":
        thread_id = chat.get("thread_id")
        if not thread_id:
            tg_send_text(cfg, chat_id, "No thread yet — send a message to start one.")
            return True
        thread = capy_get_thread(cfg, thread_id)
        if thread is None:
            chat["thread_id"] = None
            save_state(cfg.state_path, state)
            tg_send_text(cfg, chat_id, "The old thread is gone; the next message starts a new one.")
        else:
            tg_send_text(cfg, chat_id, f"Thread {thread_id}\nStatus: {thread.get('status')}\nTitle: {thread.get('title') or '(untitled)'}")
        return True
    return False


def handle_message(cfg: Config, message: Dict[str, Any], state: Dict[str, Any]) -> None:
    sender = message.get("from") or {}
    sender_id = str(sender.get("id", ""))
    chat_id = message["chat"]["id"]
    if cfg.allowed_user and sender_id != cfg.allowed_user:
        log(f"ignored message from unauthorized user {sender_id}")
        return
    text = (message.get("text") or message.get("caption") or "").strip()
    chat = chat_state(state, chat_id)
    if text.startswith("/") and not message.get("photo") and not message.get("document"):
        try:
            if handle_command(cfg, chat_id, text, chat, state):
                return
        except RelayError as exc:
            log(f"command error: {exc}")
            tg_send_text(cfg, chat_id, f"Command failed: {exc}")
            return
    files = attachments_from_message(cfg, message)
    if not text and not files:
        tg_send_text(cfg, chat_id, "Send text or a photo/document.")
        return
    if not text:
        text = "See the attached file."
    tg_typing(cfg, chat_id)
    try:
        drain_pending(cfg, chat_id, chat, state)
        thread_id = chat.get("thread_id")
        if thread_id:
            ok = capy_send_message(cfg, thread_id, text, files)
            if not ok:
                chat["thread_id"] = None
                chat["cursor"] = None
                chat["seen"] = []
                thread_id = None
        if not thread_id:
            chat["thread_id"] = capy_create_thread(cfg, text, files)
            chat["cursor"] = None
            chat["seen"] = []
            save_state(cfg.state_path, state)
        wait_for_reply(cfg, chat_id, chat, state)
    except RelayError as exc:
        log(f"relay error: {exc}")
        tg_send_text(cfg, chat_id, f"Capy error: {exc}")
    except Exception as exc:  # noqa: BLE001 - keep the bot alive on unexpected errors
        log("unexpected error:\n" + traceback.format_exc())
        tg_send_text(cfg, chat_id, f"Unexpected relay error: {exc}")


def check_config(cfg: Config) -> int:
    problems = cfg.validate()
    if problems:
        for p in problems:
            print(f"- {p}")
        return 1
    me = tg_call(cfg, "getMe")
    print(f"Telegram bot OK: @{me.get('username')}")
    resp = requests.get(f"{cfg.capy_api}/projects", headers=cfg.capy_headers(), timeout=30)
    if resp.status_code != 200:
        print(f"Capy key check failed: {_capy_error(resp)}")
        return 1
    projects = resp.json().get("items") or []
    print(f"Capy key OK: {len(projects)} project(s) visible")
    if cfg.project_id and cfg.project_id not in {p.get("id") for p in projects}:
        print(f"Warning: CAPY_PROJECT_ID {cfg.project_id} is not in the visible projects list")
    if cfg.model_id:
        print(f"Model: {cfg.model_id}")
    else:
        print("Model: (not set — Capy will use the key principal's default; free-with-ads models cannot run via API)")
    if cfg.device_id:
        print(f"Device target: {cfg.device_id} ({cfg.device_kind}: {cfg.device_root})")
    else:
        print("Device target: none (threads run on a cloud machine — needs a plan or balance)")
    return 0


def run(cfg: Config) -> int:
    problems = cfg.validate()
    if problems:
        for p in problems:
            log(f"config error: {p}")
        return 1
    state = load_state(cfg.state_path)
    offset: Optional[int] = None
    log("Jarvis relay starting (long polling)")
    while True:
        try:
            params: Dict[str, Any] = {"timeout": 25, "allowed_updates": ["message"]}
            if offset is not None:
                params["offset"] = offset
            updates = tg_call(cfg, "getUpdates", timeout=40, **params)
            for update in updates or []:
                offset = update.get("update_id", 0) + 1
                message = update.get("message")
                if not message:
                    continue
                try:
                    handle_message(cfg, message, state)
                except Exception:  # noqa: BLE001
                    log("error handling update:\n" + traceback.format_exc())
        except KeyboardInterrupt:
            log("stopped")
            return 0
        except RelayError as exc:
            log(f"telegram error: {exc}")
            time.sleep(3)
        except requests.RequestException as exc:
            log(f"network error: {exc}")
            time.sleep(3)
        except Exception:  # noqa: BLE001
            log("unexpected loop error:\n" + traceback.format_exc())
            time.sleep(3)


DEFAULT_BRIEF_PROMPT = (
    "Morning brief: read profile.md, deadlines.md, sat/plan.md, and "
    "pipeline/opportunities.csv, then send today's 150-word brief."
)


def run_brief(cfg: Config, text: str, chat_id_arg: Optional[str] = None) -> int:
    """Send a prompt as if it came from Telegram, wait for the reply, and post it to the chat.

    Used by Windows Task Scheduler for the daily briefing. Reuses the relay's
    thread mapping and reply forwarding; the bot cannot trigger itself through
    Telegram, so this calls Capy directly and posts the answer to the chat.
    """
    problems = cfg.validate()
    if problems:
        for p in problems:
            log(f"config error: {p}")
        return 1
    state = load_state(cfg.state_path)
    chats = state.get("chats") or {}
    chat_id: Optional[int] = None
    if chat_id_arg:
        chat_id = int(chat_id_arg)
    elif os.environ.get("TELEGRAM_CHAT_ID", "").strip():
        chat_id = int(os.environ["TELEGRAM_CHAT_ID"].strip())
    elif chats:
        chat_id = int(next(iter(chats.keys())))
    if chat_id is None:
        log("no Telegram chat known yet: message the bot once, or set TELEGRAM_CHAT_ID")
        return 1
    sender_id = int(cfg.allowed_user) if cfg.allowed_user.isdigit() else 0
    message = {
        "message_id": 0,
        "from": {"id": sender_id},
        "chat": {"id": chat_id},
        "text": text,
    }
    handle_message(cfg, message, state)
    return 0


def main() -> int:
    load_dotenv(HERE / ".env")
    cfg = Config()
    args = sys.argv[1:]
    if "--check" in args:
        return check_config(cfg)
    if "--brief" in args:
        idx = args.index("--brief")
        rest = args[idx + 1:]
        chat_id_arg: Optional[str] = None
        if "--chat-id" in rest:
            ci = rest.index("--chat-id")
            chat_id_arg = rest[ci + 1] if ci + 1 < len(rest) else None
            rest = rest[:ci] + rest[ci + 2:]
        text = " ".join(rest).strip() or DEFAULT_BRIEF_PROMPT
        return run_brief(cfg, text, chat_id_arg)
    return run(cfg)


if __name__ == "__main__":
    raise SystemExit(main())
