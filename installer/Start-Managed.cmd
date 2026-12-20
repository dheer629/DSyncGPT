@echo off
setlocal
if not defined DVSYNQ_SITE_POLICY set "DVSYNQ_SITE_POLICY=%ProgramData%\DVSynq\site-policy.json"
if not exist "%DVSYNQ_SITE_POLICY%" (
  echo Managed launch stopped. Ask the inventory owner for the approved site-policy.json.
  echo See MANAGED_SITES.md in this directory.
  pause
  exit /b 2
)
set "DVSYNQ_HOME=%LOCALAPPDATA%\DVSynq-Managed"
"%~dp0DVSynq.exe"
exit /b %ERRORLEVEL%
