# Registers "Jarvis Relay" to start at Windows logon and starts it now.
# Run from PowerShell:  powershell -ExecutionPolicy Bypass -File .\install-task.ps1
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not (Test-Path (Join-Path $here ".env"))) {
  Write-Error "Copy .env.example to .env and fill it in before installing."
  exit 1
}
$pythonw = (Get-Command pythonw.exe -ErrorAction SilentlyContinue).Source
if (-not $pythonw) {
  Write-Error "pythonw.exe not found on PATH. Install Python or edit this script to use your python.exe path."
  exit 1
}
$action = New-ScheduledTaskAction -Execute $pythonw -Argument "`"$here\relay.py`"" -WorkingDirectory $here
$trigger = New-ScheduledTaskTrigger -AtLogOn
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
Register-ScheduledTask -TaskName "Jarvis Relay" -Action $action -Trigger $trigger -Settings $settings -Description "Telegram <-> Capy Jarvis relay" -Force | Out-Null
Start-ScheduledTask -TaskName "Jarvis Relay"
Write-Host "Installed and started 'Jarvis Relay'. Logs: $here\relay.log"
