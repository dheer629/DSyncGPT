$ErrorActionPreference = 'Stop'
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_ENVIRONMENT -ne 'github-hosted') { throw 'Disposable GitHub runner required.' }
$policy = Join-Path ([Environment]::GetFolderPath('CommonApplicationData')) 'DVSynq\site-policy.json'
if (Test-Path $policy) { throw 'Unexpected existing machine policy.' }
$root = Join-Path $env:RUNNER_TEMP 'managed-install'
$exe = Join-Path $root 'DVSynq.exe'
$env:DVSYNQ_SITE_POLICY = (Resolve-Path docs/site-policy.example.json).Path
function Invoke-Checked([string]$Program, [string]$Arguments, [int]$Expected = 0) {
    $p = Start-Process -FilePath $Program -ArgumentList $Arguments -Wait -PassThru
    if ($p.ExitCode -ne $Expected) { throw "$Program returned $($p.ExitCode), expected $Expected" }
}
function Install-Candidate([string]$File) {
    Invoke-Checked $File "/VERYSILENT /NORESTART /SUPPRESSMSGBOXES /DIR=""$root"""
    if (!(Test-Path $exe)) { throw 'Installed executable missing.' }
}
function Confirm-Candidate {
    if ((Get-FileHash $exe).Hash -ne (Get-FileHash 'dist/DVSynq/DVSynq.exe').Hash) { throw 'Installed image differs.' }
    Invoke-Checked $exe '--check-managed' 42
    Invoke-Checked $exe '--smoke'
}
$setup = 'dist/DVSynq-Setup-1.1.30.exe'
Install-Candidate $setup
Confirm-Candidate
Write-Host 'Clean install verified. Missing machine policy locked despite alternate policy environment.'
Invoke-Checked (Join-Path $root 'unins000.exe') '/VERYSILENT /NORESTART /SUPPRESSMSGBOXES'
if (Test-Path $exe) { throw 'Uninstall left the executable behind.' }
Install-Candidate "previous/$setup"
$managedHome = Join-Path $env:LOCALAPPDATA 'DVSynq-Managed'
New-Item -ItemType Directory -Path $managedHome -Force | Out-Null
$sentinel = Join-Path $managedHome 'upgrade.fixture'
Set-Content -LiteralPath $sentinel -Value 'preserve'
Install-Candidate $setup
Confirm-Candidate
if ((Get-Content $sentinel) -ne 'preserve') { throw 'Profile lost during upgrade.' }
Write-Host 'RC4 upgrade verified.'
New-Item -ItemType Directory -Path (Split-Path $policy) -Force | Out-Null
[IO.File]::Copy($env:DVSYNQ_SITE_POLICY, $policy, $false)
try {
    Invoke-Checked $exe '--check-managed'
    Set-Content $policy '{"version":1,"targets":[]}'
    Invoke-Checked $exe '--check-managed' 42
    Write-Host 'Enrolled machine policy accepted and malformed policy locked.'
} finally {
    Remove-Item -LiteralPath $policy
}
