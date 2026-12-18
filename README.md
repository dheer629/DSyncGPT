<div align="center">
  <img src="assets/dvsynq.png" width="88" alt="DVSynq AI logo">
  <h1>DVSynq AI</h1>
  <p><strong>Think. Connect. Command.</strong></p>
  <p>A Windows terminal for SSH sessions, file transfers and Kubernetes operations.<br>Compare hosts side by side and review AI commands before they run.</p>
  <p>
    <a href="https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.26"><img alt="Version 1.1.26" src="https://img.shields.io/badge/release-1.1.26-00676e"></a>
    <a href="https://github.com/dheer629/DSyncGPT/actions/workflows/ci.yml"><img alt="Build and integration tests" src="https://github.com/dheer629/DSyncGPT/actions/workflows/ci.yml/badge.svg?branch=main"></a>
    <a href="https://github.com/dheer629/DSyncGPT/actions/workflows/gui.yml"><img alt="Windows launch check" src="https://github.com/dheer629/DSyncGPT/actions/workflows/gui.yml/badge.svg?branch=main"></a>
    <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-37465f"></a>
  </p>
  <p><strong><a href="https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/DVSynq-Setup-1.1.26.exe">Install for Windows x64</a></strong> &nbsp; · &nbsp; <a href="https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/DVSynq-Windows-1.1.26.zip">Portable ZIP</a> &nbsp; · &nbsp; <a href="docs/USER_GUIDE.md">Read the guide</a> &nbsp; · &nbsp; <a href="https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/DVSynq-User-Guide-1.1.26.pdf">Download PDF</a></p>
</div>

[![Four connected terminals arranged in a grid with the target selector open](docs/images/1.1.23/group.jpg)](docs/USER_GUIDE.md#identify-and-select-targets)

**New in [1.1.26](CHANGELOG.md)** · Open Ericli in a separate Windows Command Prompt from **Settings → AI agent**. Review the launcher path and continue with browser sign-in if prompted. The [illustrated guide](docs/USER_GUIDE.md) includes 41 screenshots and an [offline edition](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/DVSynq-User-Guide-1.1.26.zip).

## Start with one terminal

1. Download the [installer and SHA256SUMS.txt](https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.26). Compare the installer hash with the matching entry before launching it. Save your work and close running DVSynq or DheerTerm windows before upgrading.
2. Run Setup and choose **Add the dvsynq command to PATH**. For portable use, extract the Windows ZIP and launch `DVSynq\DVSynq.exe`.
3. Open **Ctrl+T**, enter `local://` and run `hostname`. Press **Ctrl+N** to save an SSH host. Verify the server fingerprint on first connection. AI is optional.

```powershell
Get-FileHash .\DVSynq-Setup-1.1.26.exe -Algorithm SHA256
```

## Explore the workspace

| [Compare sessions](docs/USER_GUIDE.md#send-or-collect-a-command) | [Transfer files](docs/USER_GUIDE.md#6-transfer-files) |
|---|---|
| [![Collected output grouped by host](docs/images/1.1.23/compare.jpg)](docs/images/1.1.23/compare.jpg) | [![Local and remote file panes](docs/images/1.1.23/transfer.jpg)](docs/images/1.1.23/transfer.jpg) |
| **Ctrl+Shift+B** selects targets. **Type** writes to each live shell. **Collect** runs a separate SSH command and groups the results. | **Ctrl+Shift+S** opens local and remote folders. Inspect the queue, choose SFTP or SCP and edit remote text files. |
| **[Investigate Kubernetes](docs/USER_GUIDE.md#8-kubernetes-health-checks)** | **[Review AI commands](docs/USER_GUIDE.md#review-every-ai-shell-command)** |
| [![Kubernetes health check](docs/images/1.1.23/kube.jpg)](docs/images/1.1.23/kube.jpg) | [![Approval prompt showing the command and target](docs/images/1.1.23/review.jpg)](docs/images/1.1.23/review.jpg) |
| Check context and namespace, inspect pod restarts and compare current and previous container logs. | Inspect the exact command and target. Reject it or approve once per target. Editing a command starts another review. |

## Choose a workflow

| Goal | Where to start |
|---|---|
| Organize connections | [Connect](docs/USER_GUIDE.md#3-connect-and-import-sessions) · SSH, local, serial, Telnet, saved folders, jump hosts and session imports |
| Troubleshoot connectivity | [Tunnels and Tunnel Doctor](docs/USER_GUIDE.md#7-ssh-tunnels-and-tunnel-doctor) · local, remote and dynamic forwarding |
| Read lengthy output | [Page view](docs/USER_GUIDE.md#read-and-format-terminal-output) · zoom, fonts, bold, italics, underline and a readable snapshot |
| Extract incident evidence | [Search and text tools](docs/USER_GUIDE.md#5-find-and-replace-text) · regex, bookmarks, filters, comparisons and editable copies |
| Compare host health | [Pulse](docs/USER_GUIDE.md#9-monitor-hosts-with-pulse) and [Insight](docs/USER_GUIDE.md#11-diagnose-with-insight) · monitor resources and trace a request across tabs |
| Reuse operational knowledge | [Memory](docs/USER_GUIDE.md#12-search-local-knowledge) · local documents, OCR, source citations and command history |
| Repeat a procedure | [Flow](docs/USER_GUIDE.md#13-automate-with-flow) and [Documents](docs/USER_GUIDE.md#15-write-a-method-of-procedure) · snippets, macros, Python scripts and exportable MOPs |
| Prepare another workstation | [Vault](docs/USER_GUIDE.md#14-manage-credentials-in-vault), [backup](docs/USER_GUIDE.md#back-up-settings) and [layouts](docs/USER_GUIDE.md#16-arrange-your-workspace) |

## Connect an AI provider

Choose **Settings → AI agent → Provider**. After authorization, verify the model, choose **Test connection** and **Save**. [Browser setup with screenshots](docs/BROWSER_SIGN_IN.md) · [All 17 provider settings](docs/USER_GUIDE.md#provider-and-credential-reference)

| Provider | Browser options |
|---|---|
| Ericli (external CLI) | Launch the installed client in CMD. Set `DVSYNQ_ERICLI_PATH` to a trusted local launcher if needed. Ericli controls its own sign-in and commands. |
| [EricAI](docs/ERICAI.md) | Sign in through the installed EricAI Python client. Browse authorized models or supply the model ID. |
| OpenRouter | Authorize in the browser to save an OpenRouter key. |
| OpenAI | Continue with ChatGPT for eligible plan usage, or enter an API key. |
| Gemini | Load a Google Desktop OAuth client JSON and sign in with Google. |
| Azure OpenAI | Use a registered Microsoft Entra desktop app, resource URL and deployment name. |
| Other hosted providers | Open the provider portal to create a key. Switching to OpenRouter is a separate service choice. |
| Ollama, LM Studio and custom endpoints | Use your own server and its authentication requirements. |

- **AI shell commands** require approval in every mode and run in the approved terminals. Manual broadcasts, file actions and background checks have separate controls. Disable MultiExec before entering credentials.
- **Data handling** · Windows protects saved credentials with DPAPI. Review prompts, attached files, retrieved documents and terminal output before sending them to a hosted model. Check logs and reports before sharing.

## Keyboard shortcuts

| Find and edit | Action | Navigate | Action |
|---|---|---|---|
| Ctrl+F / Ctrl+H | Find / replace in a copy of output | Ctrl+Tab / Ctrl+Shift+Tab | Next / previous tab |
| F3 / Shift+F3 | Next / previous match | Ctrl+1–8 / Ctrl+9 | Numbered / last tab |
| Ctrl+Shift+H | Search all tabs | Ctrl+Shift+G | Toggle grid |
| F4 / Shift+F4 | Next / previous result | Ctrl+Shift+P | Command palette |
| Ctrl+plus / minus / 0 | Zoom in / out / reset | Ctrl+/ | [Search shortcuts](docs/USER_GUIDE.md#20-windows-keyboard-shortcuts) |

**Ctrl+C** copies a selection or interrupts the foreground command when nothing is selected. Use **Edit → Pass Ctrl keys to shell** for terminal editors.

## Use the command line

Open a new PowerShell window after installation. Replace the sample session names and namespace with your own.

```powershell
dvsynq version
dvsynq sessions --json
dvsynq connect ALPHA9
dvsynq kube ALPHA9 -n prod-demo
dvsynq monitor ALPHA9 BRAVO9 --watch 30
```

[CLI examples](docs/USER_GUIDE.md#18-command-line-reference) · [Data folder](docs/USER_GUIDE.md#19-configuration-and-storage) · [Troubleshooting](docs/USER_GUIDE.md#21-troubleshooting)

## Build and verify

For a Windows build with bundled Python, extract the [BuildKit](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/DVSynq-BuildKit-1.1.26.zip) and run `Build_EXE.bat`. For development from a checkout, use Python 3.12 in a virtual environment.

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
python -m dvsynq --selftest
python -m dvsynq --browser
```

[Build results](https://github.com/dheer629/DSyncGPT/actions) · [Release assets](https://github.com/dheer629/DSyncGPT/releases) · [Report an issue](https://github.com/dheer629/DSyncGPT/issues/new) · [License](LICENSE)

Created by **[Dheeraj Vishwakarma](https://www.linkedin.com/in/dheeraj-vishwakarma-61350918)**.
