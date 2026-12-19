<div align="center">
  <img src="assets/dvsynq.png" width="88" alt="DVSynq AI logo">
  <h1>DVSynq AI</h1>
  <p><strong>One Windows workspace for SSH, file transfers and Kubernetes.</strong></p>
  <p>Compare host output side by side, follow a failing pod into its logs<br>and review each AI shell command before it runs in your terminal.</p>
  <p>
    <a href="https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.28"><img alt="Version 1.1.28" src="https://img.shields.io/badge/release-1.1.28-00676e"></a>
    <a href="https://github.com/dheer629/DSyncGPT/actions/workflows/ci.yml"><img alt="Build and integration tests" src="https://github.com/dheer629/DSyncGPT/actions/workflows/ci.yml/badge.svg?branch=main"></a>
    <a href="https://github.com/dheer629/DSyncGPT/actions/workflows/gui.yml"><img alt="Windows launch check" src="https://github.com/dheer629/DSyncGPT/actions/workflows/gui.yml/badge.svg?branch=main"></a>
    <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-37465f"></a>
  </p>
  <p><strong><a href="https://github.com/dheer629/DSyncGPT/releases/download/v1.1.28/DVSynq-Setup-1.1.28.exe">Install for Windows x64</a></strong> &nbsp; · &nbsp; <a href="https://github.com/dheer629/DSyncGPT/releases/download/v1.1.28/DVSynq-Windows-1.1.28.zip">Portable ZIP</a> &nbsp; · &nbsp; <a href="docs/USER_GUIDE.md">Read the guide</a> &nbsp; · &nbsp; <a href="https://github.com/dheer629/DSyncGPT/releases/download/v1.1.28/DVSynq-User-Guide-1.1.28.pdf">Download PDF</a></p>
</div>

<p align="center">
  <a href="#release-validation">Validation</a> &nbsp; · &nbsp;
  <a href="#inside-the-workspace">Screenshots</a> &nbsp; · &nbsp;
  <a href="#start-with-one-terminal">Quick start</a> &nbsp; · &nbsp;
  <a href="#connect-an-ai-provider">AI setup</a> &nbsp; · &nbsp;
  <a href="#keyboard-shortcuts">Shortcuts</a> &nbsp; · &nbsp;
  <a href="#use-the-command-line">CLI</a>
</p>

[![DVSynq checking the release downloads and counting the end-to-end test results in two local terminals](docs/validation/1.1.26/live/workspace.png)](docs/validation/1.1.26/live/workspace.png)

*Two live terminals, one release check.* The installer, portable build and both guides matched their published hashes. The adjoining terminal reads the [original test reports](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/DVSynq-E2E-report.zip) with [verify.py](docs/validation/1.1.26/verify.py).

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

## Release validation

**167 scenarios passed · 661 checks passed · 6 suites** &nbsp; [View the complete results](docs/validation/1.1.26/README.md)

The [v1.1.26 run](https://github.com/dheer629/DSyncGPT/actions/runs/50315986599) used OpenSSH, live forwarding traffic, a Kubernetes test cluster, generated documents and local OCR. The [Windows launch run](https://github.com/dheer629/DSyncGPT/actions/runs/50315986778) tested the packaged app and installer. Select a suite for individual outputs and full-size captures.

| Suite | Scenarios | Checks | What the run showed |
|:---|---:|---:|:---|
| [Terminal and workspace](docs/validation/1.1.26/ui.md) | 68 | 199 | A broadcast reached two selected terminals. The third stayed untouched. |
| [Operations and CLI](docs/validation/1.1.26/dvsynq.md) | 47 | 208 | Pulse matched the host’s CPU count, memory total and disk usage. |
| [SSH forwarding](docs/validation/1.1.26/tunnels.md) | 11 | 59 | Local, reverse and SOCKS5 forwards carried web traffic. Tunnel Doctor identified a server refusal. |
| [Document search](docs/validation/1.1.26/rag.md) | 12 | 46 | The expected source ranked first for 8 of 10 questions and in the top three for all 10. |
| [Text files and OCR](docs/validation/1.1.26/npp_ocr.md) | 13 | 75 | The suite processed 26 text files and 14 image or scan inputs. OCR results survived restart. |
| [AI and command approval](docs/validation/1.1.26/ai.md) | 16 | 74 | A local server checked 16 provider protocols and headers. Approved commands ran on real SSH sessions. |

> **Scope** &nbsp; The lab used isolated accounts and sample workloads. Live provider access, corporate SSO and physical devices remain unverified. The OpenRouter live test was skipped because the CI key was absent. [Coverage and limitations](docs/validation/1.1.26/README.md#what-was-exercised)

## Inside the workspace

### Compare hosts before you act

Press **Ctrl+Shift+B** to select targets. **Type** sends input to the selected terminals. **Collect** runs an SSH command separately and groups the replies. In this run, three sessions returned configuration files. The DELTA file showed `file_mediation=stopped`. The comparison highlighted the differing lines without typing into the open shells.

[![Three configuration results with differences highlighted in the multi-tab comparison](docs/validation/1.1.26/dvsynq/S26.png)](docs/validation/1.1.26/dvsynq/S26.png)

| Investigate a failing pod | Verify a file transfer |
|:---|:---|
| [![Kubernetes health sweep in the prod-demo test namespace](docs/validation/1.1.26/dvsynq/S13.png)](docs/validation/1.1.26/dvsynq/S13.png) | [![SFTP folder transfer with the transfer queue open](docs/validation/1.1.26/dvsynq/S38.png)](docs/validation/1.1.26/dvsynq/S38.png) |
| **Kube** found one ready node, a running web pod and a failing pod. When the runtime had discarded the previous log, [the log view](docs/validation/1.1.26/dvsynq/S14.png) explained the fallback to the current container. | **Transfer** uploaded three files across two folders. The binary matched byte for byte. A separate [SCP round trip](docs/validation/1.1.26/dvsynq/S11.png) returned the same SHA-256 digest. |
| **Diagnose a refused forward** | **Check the source of an answer** |
| [![Tunnel Doctor showing a forwarding refusal and suggested actions](docs/validation/1.1.26/tunnels/S08a.png)](docs/validation/1.1.26/tunnels/S08a.png) | [![Local document viewer highlighting the source passage](docs/validation/1.1.26/rag/S04a.png)](docs/validation/1.1.26/rag/S04a.png) |
| The SSH shell worked while forwarding failed. **Tunnel Doctor** traced the refusal to `AllowTcpForwarding no`. The diagnostic stayed out of the interactive shell. | **Memory** opened the source passage from a search result. The scale test indexed 5,587 passages from 300 documents. [See an OCR example](docs/validation/1.1.26/npp_ocr/S09b.png). |

### See exactly what ran

The local follow-up called the Brain command tool directly. The first request proposed hashing the portable ZIP. **Reject** left the terminal unchanged. **Approve** on a separate installer request printed the command in the active terminal and returned a [matching digest](docs/validation/1.1.26/README.md#follow-a-command-from-approval-to-output).

| 1 &nbsp; Review the target | 2 &nbsp; Reject the ZIP command | 3 &nbsp; Approve the installer check |
|:---|:---|:---|
| [![Approval card for a ZIP checksum](docs/validation/1.1.26/live/approval.png)](docs/validation/1.1.26/live/approval.png) | [![Rejected request and unchanged terminal](docs/validation/1.1.26/live/rejected.png)](docs/validation/1.1.26/live/rejected.png) | [![Approved command and installer digest in the active terminal](docs/validation/1.1.26/live/approved.png)](docs/validation/1.1.26/live/approved.png) |

[Find and Replace](docs/validation/1.1.26/live/replace.png) · [Page view](docs/validation/1.1.26/live/reader.png) · [Spelling suggestions](docs/validation/1.1.26/live/spelling.png) · [CLI monitoring](docs/validation/1.1.26/dvsynq/S32.png) · [All screenshots and results](docs/validation/1.1.26/README.md)

## Start with one terminal

1. Download the [installer and SHA256SUMS.txt](https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.28). Compare the installer hash with the matching entry before launching it. Save your work and close running DVSynq or DheerTerm windows before upgrading.
2. Run Setup and choose **Add the dvsynq command to PATH**. For portable use, extract the Windows ZIP and launch `DVSynq\DVSynq.exe`.
3. Open **Ctrl+T**, enter `local://` and run `hostname`. Press **Ctrl+N** to save an SSH host. Verify the server fingerprint on first connection. AI is optional.

```powershell
Get-FileHash .\DVSynq-Setup-1.1.28.exe -Algorithm SHA256
```

[Illustrated user guide](docs/USER_GUIDE.md) · [Offline guide](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.28/DVSynq-User-Guide-1.1.28.zip) · [What changed](CHANGELOG.md)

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

For a Windows build with bundled Python, extract the [BuildKit](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.28/DVSynq-BuildKit-1.1.28.zip) and run `Build_EXE.bat`. For development from a checkout, use Python 3.12 in a virtual environment.

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
python -m dvsynq --selftest
python -m dvsynq --browser
```

[Build results](https://github.com/dheer629/DSyncGPT/actions) · [Release assets](https://github.com/dheer629/DSyncGPT/releases) · [Report an issue](https://github.com/dheer629/DSyncGPT/issues/new) · [License](LICENSE)

Created by **[Dheeraj Vishwakarma](https://www.linkedin.com/in/dheeraj-vishwakarma-61350918)**.
