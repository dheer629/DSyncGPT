<div align="center">
  <img src="assets/dvsynq.png" width="88" alt="DVSynq AI logo">
  <h1>DVSynq AI</h1>
  <p><strong>One Windows workspace for SSH, file transfers and Kubernetes.</strong></p>
  <p>Compare host output side by side, follow a failing pod into its logs<br>and review each AI shell command before it runs in your terminal.</p>
  <p>
    <a href="https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.29"><img alt="Version 1.1.29" src="https://img.shields.io/badge/release-1.1.29-00676e"></a>
    <a href="https://github.com/dheer629/DSyncGPT/actions/workflows/ci.yml"><img alt="Build and integration tests" src="https://github.com/dheer629/DSyncGPT/actions/workflows/ci.yml/badge.svg?branch=main"></a>
    <a href="https://github.com/dheer629/DSyncGPT/actions/workflows/gui.yml"><img alt="Windows launch check" src="https://github.com/dheer629/DSyncGPT/actions/workflows/gui.yml/badge.svg?branch=main"></a>
    <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-37465f"></a>
  </p>
  <p><strong><a href="https://github.com/dheer629/DSyncGPT/releases/download/v1.1.29/DVSynq-Setup-1.1.29.exe">Install for Windows x64</a></strong> &nbsp; · &nbsp; <a href="https://github.com/dheer629/DSyncGPT/releases/download/v1.1.29/DVSynq-Windows-1.1.29.zip">Portable ZIP</a> &nbsp; · &nbsp; <a href="docs/USER_GUIDE.md">Read the guide</a> &nbsp; · &nbsp; <a href="https://github.com/dheer629/DSyncGPT/raw/refs/heads/main/docs/releases/DVSynq-User-Guide-1.1.29.pdf">Download PDF</a> &nbsp; · &nbsp; <a href="https://github.com/dheer629/DSyncGPT/raw/refs/heads/main/docs/releases/DVSynq-User-Guide-1.1.29.zip">Offline guide</a></p>
</div>

<p align="center"><a href="#start-with-one-terminal">Quick start</a> · <a href="#choose-a-workflow">Features</a> · <a href="docs/SCREENSHOTS.md">Screenshots</a> · <a href="#connect-an-ai-provider">AI setup</a> · <a href="#keyboard-shortcuts">Shortcuts</a> · <a href="#release-validation">Validation</a></p>

[![DVSynq workspace with multiple lab terminals and docked file panes](docs/images/handbook/workspace.png)](docs/images/handbook/workspace.png)

*Windows x64 · v1.1.29 · The workspace above uses test sessions. You can start with a local shell and no AI account.*

> **Managed sites candidate** · [Set up the site inventory and review commands](docs/MANAGED_SITES.md). A workspace without a policy stays unmanaged. Older downloads do not include managed mode.

> **Release status** · Downloads above are the unsigned 1.1.29 build. The main branch contains the 1.1.30 candidate. Review [Windows release qualification](docs/PRODUCTION.md) before enterprise deployment.

### Preview the 1.1.30 workspace

[![Three local terminals with Billing in focus and new output on Gateway](docs/images/terminal-focus.png)](docs/images/terminal-focus.png)

**Billing** is the current terminal. **Gateway** has new output and is the only checked command recipient. Press **Ctrl+Shift+Space** to find a terminal by name, host or status. [How tab selection works](docs/USER_GUIDE.md#4-work-with-terminal-tabs)

## Start with one terminal

1. **Install or unzip.** From the [Windows release](https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.29), download Setup or the portable ZIP and `SHA256SUMS.txt`. Compare the file hash with its entry before running Setup or extracting the ZIP. [Installation and upgrade instructions](docs/USER_GUIDE.md#1-install-and-upgrade)
2. **Open a shell.** Press **Ctrl+T**, enter `local://` and connect. Run `hostname`. The result should be your workstation name.
3. **Try the controls.** Press **Ctrl+F** to find that name. Use **+** and **−** to resize the output. Press **Ctrl+N** when you are ready to save an SSH session.

<details>
<summary>Verify the Windows download in PowerShell</summary>

Run the matching command in the download directory. Compare the entire SHA-256 value. Stop if the values differ.

```powershell
Get-FileHash .\DVSynq-Setup-1.1.29.exe -Algorithm SHA256
Get-FileHash .\DVSynq-Windows-1.1.29.zip -Algorithm SHA256
```

</details>

## Choose a workflow

| I want to… | Start here |
|---|---|
| Move my existing sessions | [Connect](docs/USER_GUIDE.md#3-connect-and-import-sessions) · [PuTTY, SuperPuTTY, MobaXterm, SecureCRT and OpenSSH imports](docs/USER_GUIDE.md#import) · [Vault](docs/USER_GUIDE.md#14-manage-credentials-in-vault) |
| Manage several shells | [Tabs and grids](docs/USER_GUIDE.md#4-work-with-terminal-tabs) · [Target selection](docs/USER_GUIDE.md#identify-and-select-targets) · [Type and Collect](docs/USER_GUIDE.md#send-or-collect-a-command) · [Compare sites](docs/USER_GUIDE.md#compare-two-sites) |
| Read and search output | [Fonts and zoom](docs/USER_GUIDE.md#read-and-format-terminal-output) · [Page view](docs/USER_GUIDE.md#read-a-terminal-snapshot) · [Find and Replace](docs/USER_GUIDE.md#5-find-and-replace-text) · [Filters and bookmarks](docs/USER_GUIDE.md#filter-bookmark-and-transform) · [Text tools](docs/USER_GUIDE.md#clean-text-in-the-workbench) |
| Work with files | [SFTP and SCP](docs/USER_GUIDE.md#6-transfer-files) · [Queue](docs/USER_GUIDE.md#check-the-queue-and-protocol) · [Remote editor](docs/USER_GUIDE.md#edit-a-remote-text-file) · [Logs](docs/USER_GUIDE.md#record-and-review-session-logs) |
| Diagnose connectivity | [Port forwarding](docs/USER_GUIDE.md#choose-a-forwarding-direction) · [Tunnel Doctor](docs/USER_GUIDE.md#7-ssh-tunnels-and-tunnel-doctor) · [DNS](docs/USER_GUIDE.md#check-name-resolution) · [Token claims](docs/USER_GUIDE.md#inspect-token-claims-locally) |
| Investigate an incident | [Kubernetes](docs/USER_GUIDE.md#8-kubernetes-health-checks) · [Pulse](docs/USER_GUIDE.md#9-monitor-hosts-with-pulse) · [Insight](docs/USER_GUIDE.md#11-diagnose-with-insight) · [Safe diagnosis](docs/USER_GUIDE.md#safe-diagnosis) · [Handover](docs/USER_GUIDE.md#turn-evidence-into-a-handover) |
| Ask AI for help | [Brain setup](docs/USER_GUIDE.md#10-set-up-dvsynq-brain) · [Spelling](docs/USER_GUIDE.md#ask-a-question-and-check-spelling) · [Attachments](docs/USER_GUIDE.md#attach-evidence-to-a-conversation) · [Command approval](docs/USER_GUIDE.md#review-every-ai-shell-command) |
| Turn evidence into a procedure | [Memory](docs/USER_GUIDE.md#12-search-local-knowledge) · [OCR](docs/USER_GUIDE.md#verify-an-ocr-result) · [History](docs/USER_GUIDE.md#reuse-previous-commands) · [Flow and scripts](docs/USER_GUIDE.md#13-automate-with-flow) · [MOP exports](docs/USER_GUIDE.md#15-write-a-method-of-procedure) |
| Customize or migrate | [Layouts](docs/USER_GUIDE.md#16-arrange-your-workspace) · [Themes](docs/USER_GUIDE.md#17-themes-and-accessibility) · [Backup](docs/USER_GUIDE.md#back-up-settings) · [Restore](docs/USER_GUIDE.md#restore-on-another-pc) · [Storage paths](docs/USER_GUIDE.md#19-configuration-and-storage) |

**Reference** &nbsp; [71-page illustrated guide](docs/USER_GUIDE.md) · [Screenshot index](docs/SCREENSHOTS.md) · [CLI](docs/USER_GUIDE.md#18-command-line-reference) · [All shortcuts](docs/USER_GUIDE.md#20-windows-keyboard-shortcuts) · [Troubleshooting](docs/USER_GUIDE.md#21-troubleshooting) · [Change history](CHANGELOG.md)

## Inside the workspace

### Compare hosts before you act

Select the intended tabs, verify their names, then choose **Type** for interactive input or **Collect** for parallel SSH results. Compare the exit codes before reading highlighted differences. In the 1.1.30 candidate, check the current terminal and at least one other terminal, then confirm the MultiExec recipients. In RC2, switching active tabs or changing the selection stops mirroring. Verify the receiving host and tab ID before replaying history or pasting commands. **Keep MultiExec off before entering credentials.** The older 1.1.29 download can broadcast to all connected tabs with an empty selection.

| [Identify and select targets](docs/USER_GUIDE.md#identify-and-select-targets) | [Compare two sites](docs/USER_GUIDE.md#compare-two-sites) |
|---|---|
| [![The selected tab group and the command target controls.](docs/images/1.1.23/group.jpg)](docs/images/1.1.23/group.jpg) | [![Illustrative lab values highlight a difference in file mediation status.](docs/images/handbook/comparison.png)](docs/images/handbook/comparison.png) |
| Check the selected count and colored target markers. | Filter identical rows and inspect an unexpected result in its original tab. |

| [Transfer files](docs/USER_GUIDE.md#6-transfer-files) | [Kubernetes health checks](docs/USER_GUIDE.md#8-kubernetes-health-checks) |
|---|---|
| [![Transfer shows local and remote folders alongside the transfer queue.](docs/images/1.1.23/transfer.jpg)](docs/images/1.1.23/transfer.jpg) | [![Kube runs checks through the active session.](docs/images/1.1.23/kube.jpg)](docs/images/1.1.23/kube.jpg) |
| Verify both paths and the transfer direction before copying. | Check the context and namespace before opening events or previous logs. |

## Format all terminals together

Use **− / +** or type a size above the terminal. Select **Sans serif**, Arial, Calibri, Aptos or a fixed-width font. Each change applies to earlier output and new lines across every tab. Open **Format** to adjust spacing, colours and saved defaults.

| Live terminal | Page view |
|---|---|
| [![Global formatting controls with sans-serif text and spacing options](docs/images/1.1.28/format.jpg)](docs/images/1.1.28/format.jpg) | [![Document view with Arial applied to previous terminal output](docs/images/1.1.28/document.jpg)](docs/images/1.1.28/document.jpg) |
| **Ctrl+mouse wheel** zooms all tabs. **Ctrl+0** restores each session’s size. | Read selected output or a snapshot of up to 5,000 rows. Font changes also update live terminals. |

[Formatting and reset guide](docs/USER_GUIDE.md#read-and-format-terminal-output)

## Safe incident diagnosis

Open **AI → Safe diagnosis** to investigate pasted logs or a snapshot of one terminal. Review local signals before deciding whether to share the masked evidence with your selected model. This mode has no shell access, agent tools or automatic fixes.

| Review locally | Check the hypothesis |
|---|---|
| [![Masked evidence with local memory and restart signals](docs/images/1.1.27/safe.jpg)](docs/images/1.1.27/safe.jpg) | [![Example assessment with line references and alternative explanations](docs/images/1.1.27/findings.jpg)](docs/images/1.1.27/findings.jpg) |
| Inspect the numbered lines and remove confidential details before approval. | Follow each citation to the evidence. Review gaps and alternatives before planning recovery. |

[Walk through the example](docs/USER_GUIDE.md#safe-diagnosis) · Sample logs and a simulated AI reply are shown above.

### See exactly what ran

| [Check a proposal before approval](docs/USER_GUIDE.md#check-a-proposal-before-approval) | [Read a Kubernetes CLI result](docs/USER_GUIDE.md#read-a-kubernetes-cli-result) |
|---|---|
| [![The lab approval card for pwd shows the command and target before execution.](docs/images/handbook/approve.png)](docs/images/handbook/approve.png) | [![The test console shows the fallback notice, actual log command and refused database connection.](docs/images/handbook/kubecli.png)](docs/images/handbook/kubecli.png) |
| Brain asks for approval before sending a shell command. This card was captured using the local approval test. | A successful log retrieval can still show an application failure. Read the fallback notice before citing the log. |

## Connect an AI provider

Choose **Settings → AI agent → Provider**. After authorization, verify the model, choose **Test connection** and **Save**. [Browser setup with screenshots](docs/BROWSER_SIGN_IN.md) · [All 16 provider settings](docs/USER_GUIDE.md#provider-and-credential-reference)

| Provider | Browser options |
|---|---|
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

## Release validation

**v1.1.29** · [167 scenarios and 665 checks passed](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.29/DVSynq-E2E-report.zip) across six end-to-end suites. The Windows build recorded 148 passing tests and six skips. The provider matrix used a local protocol server.

[Windows build and integration tests](https://github.com/dheer629/DSyncGPT/actions/runs/50475791201) · [Windows launch check](https://github.com/dheer629/DSyncGPT/actions/runs/50475791205) · [Verify your installation](docs/USER_GUIDE.md#22-release-verification)

The guide uses lab sessions and simulated responses. Verify sign-in and model access with your own account. If a previous provider is unavailable after upgrading, choose a supported provider and test the connection before sending any data.

[Archived v1.1.26 scenario gallery](docs/validation/1.1.26/README.md) · [Release notes](docs/releases/v1.1.29.md)

## Build and verify

For a Windows build with bundled Python, extract the [BuildKit](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.29/DVSynq-BuildKit-1.1.29.zip) and run `Build_EXE.bat`. For development from a checkout, use Python 3.12 in a virtual environment.

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
python -m dvsynq --selftest
python -m dvsynq --browser
```

[Build results](https://github.com/dheer629/DSyncGPT/actions) · [Release assets](https://github.com/dheer629/DSyncGPT/releases) · [Report an issue](https://github.com/dheer629/DSyncGPT/issues/new) · [License](LICENSE)

Created by **[Dheeraj Vishwakarma](https://www.linkedin.com/in/dheeraj-vishwakarma-61350918)**.
