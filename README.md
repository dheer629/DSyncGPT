<p align="center"><img src="assets/dvsynq.png" width="120" alt="DVSynq AI logo"></p>

# DVSynq AI 1.1.21 — Think. Connect. Command.

An intelligent terminal for Windows: SSH / Telnet / Serial / local tabs with everything SuperPuTTY does, the best of
MobaXterm and SecureCRT, and an AI brain that turns plain English into literal commands and runs approval-gated operations.
Windows-native, local-first, AI-enabled.

**Developer:** Dheeraj Vishwakarma · [LinkedIn](https://www.linkedin.com/in/dheeraj-vishwakarma-61350918)
*(DVSynq AI was DheerTerm up to 1.3.4. Sessions, vault, knowledge base and settings are migrated automatically.)*

## Windows keyboard shortcuts

Press **Ctrl+/** for a searchable guide. In the desktop app, select **Edit → Pass Ctrl keys to shell** to restore terminal control sequences for shell editors. Browsers may reserve shortcuts such as Ctrl+W and Ctrl+T.

| Keys | Action |
|---|---|
| Ctrl+F, Ctrl+H | Find, replace. In a terminal, Replace opens a separate editable copy with Copy and Save actions. |
| F3, Shift+F3 | Next or previous match, wrapping at either end |
| Ctrl+Shift+H | Show the all-tabs search field even when the toolbar is hidden. Enter lists results. |
| F4, Shift+F4 | Next or previous result in the Search panel |
| Ctrl+G | Go to a line in output or an editor |
| Ctrl+N, Ctrl+T, Ctrl+O | New session, quick connect, open a text file |
| Ctrl+S | Save terminal output, the current file or the editable copy |
| Ctrl+Tab, Ctrl+Shift+Tab | Next or previous tab. Ctrl+PgDn and Ctrl+PgUp also work. |
| Ctrl+1 through Ctrl+8, Ctrl+9 | Jump to a numbered tab or the last tab |
| Ctrl+W, Ctrl+F4 | Close the active terminal using its confirmation setting |
| Ctrl+A, Ctrl+C, Ctrl+V | Select all, copy selection, paste. Ctrl+C without a terminal selection sends an interrupt. |
| Ctrl+X, Ctrl+Z, Ctrl+Y | Cut, undo and redo in editable fields |
| Ctrl+plus, Ctrl+minus, Ctrl+0 | Adjust terminal size or reset just the zoom |
| Ctrl+comma | Settings |

Search supports case, whole words, match counts and JavaScript regular expressions. Enable Regex to use capture groups such as `$1` in a replacement. Escape dismisses search. The existing Ctrl+Shift+F shortcut still finds text in the active terminal.

## DVSynq AI 1.1.19

- Use **− / +** or **Ctrl − / Ctrl +** on the active tab. Choose a fixed-width font, toggle **B**, *I* or underline, or use **Reset** to restore the session settings. These changes last for the life of the tab.
- **Page view** opens a read-only snapshot of selected text or up to 5,000 recent rows. Choose a reading font such as Segoe UI, Aptos or Arial. Copy text or close the page to return to the live terminal. Font availability depends on the PC.
- In Brain, click a spelling suggestion to replace one word. English suggestions run locally using a frequency list derived from pyspellchecker 0.9.1 (MIT, see `dvsynq/static/vendor/spelling-LICENSE.txt`). Drafts are never silently rewritten by this feature.
- AI shell commands require approval in every mode. Check the target list before approving. Edits trigger a fresh review. A command runs once per approved terminal using its current shell and working directory. Output combines stdout and stderr. The terminal may show an exit-status marker. If a command times out, check the tab before considering a retry.
- Read-only still blocks changes. Auto and console `--yes` apply only to eligible non-terminal operations. Use an interactive console to approve terminal commands. Manual typing, background monitoring and file transfers retain their existing workflows.

## New in 1.1.0

- **Every tab its own colour**, on the tab, the terminal frame, the pane header and the status bar, so you always know which site you are typing into. One colour per site folder is also available.
- **Multi-tab command mode** (Ctrl+Shift+B): pick tabs or a whole site folder. **Type** sends the command into all of them; **Collect** runs it on all of them and shows the results side by side, with differences highlighted. Dangerous commands always ask first.
- **WinSCP-style Transfer**: Local and Remote panes side by side, drag and drop both ways (whole folders, recursive), drop from or drag out to Explorer, Upload/Download buttons, F5, SFTP or SCP.
- **12 themes, each verified with real CLI output**, including Windows light (white CLI with Windows system colours) and System (follows Windows light/dark). Every terminal scheme meets a readable-contrast minimum, and Windows High Contrast always wins.
- **DVSynq Brain** does the same for you: `#` on the selected tabs, "run X on all ALPHA tabs", "compare this across the four sites".

## Documentation

- **[User guide](docs/USER_GUIDE.md)**: install and upgrade, every module, the `dvsynq` CLI, configuration, shortcuts and troubleshooting, with 99 screenshots inline.
- **[Screenshot gallery](docs/SCREENSHOTS.md)**: all 224 reference screenshots from the 1.0.0 end-to-end run against real hosts, a real Kubernetes cluster and a live AI model.

<p align="center"><img src="docs/screenshots/01-dvsynq-brand-modules-cli/s01-brand-home-screen-dvsynq-ai-logo-tagline-10-modules-developer.jpg" width="820" alt="DVSynq AI home screen"></p>

## Product ecosystem

| Module | Brand name | Capabilities | In the app |
|---|---|---|---|
| Main application | **DVSynq** | Intelligent terminal | Tabs, split/grid views, MultiExec, themes |
| AI assistant | **DVSynq Brain** | Natural language to CLI | Brain panel, `#` in the command bar, `dvsynq ask` |
| SSH manager | **DVSynq Connect** | Multi-session management | Connect panel: sessions, folders, import, quick connect, tunnels |
| File manager | **DVSynq Transfer** | SFTP and SCP | Transfer panel (Auto / SFTP / SCP; SCP fallback for hosts without SFTP), `dvsynq sftp` |
| Kubernetes | **DVSynq Kube** | Cluster management | Kube panel: health sweep, pods, logs, previous logs, events; changing actions are typed for review, never run silently; `dvsynq kube` |
| Automation | **DVSynq Flow** | Workflow automation | Flow panel: snippets, command builder, macros, Python scripts, MultiExec |
| Monitoring | **DVSynq Pulse** | Infrastructure monitoring | Pulse panel: load/CPU, memory, disk, uptime, failed units, latency, tunnels; `dvsynq monitor` |
| Troubleshooting | **DVSynq Insight** | AI root cause analysis | Insight: analyze screen, pods restarting, Pulse warnings, tunnel doctor, certificates, trace ID |
| Credential manager | **DVSynq Vault** | Secure credential storage | Identities encrypted with Windows DPAPI |
| Knowledge base | **DVSynq Memory** | Local RAG and command history | Memory panel: runbooks with citations + every command in `dvsynq.db` |
| AI agents | **DVSynq Agents** | Assisted operations | Read-only / ask / auto modes, impact warnings, MOP export |

## Brand identity

| Attribute | Value |
|---|---|
| Product name | DVSynq AI |
| Tagline | Think. Connect. Command. |
| Developer | Dheeraj Vishwakarma |
| Executable | `DVSynq.exe` |
| CLI | `dvsynq` |
| Configuration | `dvsynq.yaml` (in `%APPDATA%\DVSynq`) |
| Local database | `dvsynq.db` (SQLite command history) |
| Brand colours | Midnight Black `#07090D`, Electric Cyan `#00E5FF`, Neon Violet `#A855F7` |
| Logo | DV monogram (blue D, orange V) with a white terminal prompt and green network nodes on a black tile with a white rim |
| Version | 1.1.21 |
| Architecture | Windows-native, local-first, AI-enabled |

## Command line

The installer adds `dvsynq` to your PATH (`dvsynq.cmd` next to `DVSynq.exe`).

```text
dvsynq                                   open the DVSynq window
dvsynq connect ALPHA9                      open a session tab (in the running window, or start one)
dvsynq sessions                          list saved sessions by folder (--json)
dvsynq kube ALPHA9 -n alpha9-prod-app-1131  Kubernetes health sweep over SSH (exit 1 if pods are not running)
dvsynq kube ALPHA9 previous -n NS --pod P  previous container logs (crash loops)
dvsynq monitor ALPHA9 BRAVO9 --watch 30      load / memory / disk / latency table
dvsynq sftp ALPHA9 ls /var/log             also: get REMOTE [LOCAL], put LOCAL [REMOTE]; dvsynq scp ... forces SCP
dvsynq ai --session ALPHA9                 interactive DVSynq Brain chat in the console
dvsynq ask "Why are my Kubernetes pods restarting?" --session ALPHA9
dvsynq ask "Find certificates expiring in 30 days" --session ALPHA9
dvsynq ask "Analyse these logs and identify the root cause" --attach fileserver6.log
dvsynq ask "Compare configuration across all four sites" -s ALPHA9 -s BRAVO9 -s CHARLIE9 -s DELTA9
dvsynq ask "Generate a health check report" --session ALPHA9
dvsynq history kubectl --unique          DVSynq Memory command history
dvsynq config                            show dvsynq.yaml
```

Approvals work in the console too: changes show the command, its impact and ask `approve? [y/N]`; `--yes` approves
non-dangerous steps only, and dangerous ones always ask.

## Hot-button toolbar and Notepad++-style tools (1.3.0)

The toolbar above the terminals gives one-click access to:

- **Find in all tabs** (Ctrl+Shift+H): results appear in a Notepad++-style *Search results* panel; click a line to jump to it.
- Mark all, bookmarks (Ctrl+F2 / F2), and **Filter lines** (Ctrl+Shift+L).
- **Compare tabs** (Ctrl+Shift+K): diff the same command's output on two sites.
- **Text workbench** (Ctrl+Shift+Y): sort, dedupe, JSON/YAML, Base64, JWT, epoch, extract IPs / pods / errors, regex replace.
- Regex tester, plus save / copy output.
- AI helpers: explain, diagnose tab, analyse results.

## Dockable workspace (1.3.0)

Every panel can be resized, docked left / right / bottom, stacked as tabs, split into panes or floated as a window. Drag a panel's tab to move it, or use its ⋮ menu. **View ▾** shows or hides panels and docks; **⟲ Reset view** (or Ctrl+Shift+0) brings back the default layout.

## Quick start (Windows)

| You have | Do this |
|---|---|
| The portable zip `DVSynq-Windows-<version>.zip` | Unzip it anywhere and double-click `DVSynq\DVSynq.exe`. No install needed. Settings are kept in `%APPDATA%\DVSynq`. |
| This source folder and Python 3.11+ | Run `Run_DVSynq.bat`. The first run installs from `wheels\` offline. |
| You want to build the exe | Run `Build_EXE.bat`. It runs the tests, builds the app folder `dist\DVSynq\` and runs the smoke checks. |
| You want to check an install | Run `Smoke_Test.bat`, or `DVSynq.exe --selftest`. |

The UI is an HTML/JS front end in a native window (pywebview / Edge WebView2). `--browser` opens it in an Edge or Chrome app window instead. The engine listens on 127.0.0.1 only, and every request needs a random token that changes on each launch.

## Feature map

| Area | What you get | Taken from |
|---|---|---|
| Sessions | Folder tree with drag and drop, search, connect-all-in-folder, duplicate, move, color tags, notes | SuperPuTTY / mRemoteNG |
| Protocols | SSH (password, key, agent/Pageant, keyboard-interactive, jump host), Telnet (NAWS/TTYPE), Raw TCP, Serial (COM), local shell (pwsh/cmd/WSL), RDP/VNC launchers | SuperPuTTY + MobaXterm |
| Tabs | Tabs, Grid, Split vertical/horizontal, duplicate, rename, color, reconnect, auto-reconnect, latency, close others | SuperPuTTY |
| Broadcast | MultiExec (keystrokes mirrored to selected tabs), command bar (active/selected/all) with history | MobaXterm / SuperPuTTY / SecureCRT chat window |
| Automation | Logon actions (expect/send), startup commands, macros (record/replay), Python scripts (`dt.send / wait_for / run / screen / broadcast`) | SecureCRT |
| Snippets | Folders, button bar, command builder with `{{placeholders}}` and choice lists, PROD pack | SecureCRT button bar / Termius / Encyclopedia |
| Highlighting | Regex → ANSI color rules (errors red, warnings yellow, Running green, IPs cyan), skipped in vim/top | SecureCRT |
| SFTP | Side panel that opens on connect, upload (drag and drop), download, rename, delete, chmod, built-in editor, tail, AI analyze | MobaXterm |
| Tunnels | -L / -R / -D (SOCKS5/4a), per session or standalone, autostart, **Tunnel Doctor** with root cause and guided fixes | MobaSSHTunnel |
| X11 / agent | X11 forwarding (VcXsrv/Xming), agent forwarding | MobaXterm / PuTTY |
| Vault | Credential identities shared by many sessions, DPAPI-encrypted passwords | mRemoteNG / Royal TS |
| Import / export | PuTTY registry, SuperPuTTY XML, MobaXterm .mxtsessions/.ini, SecureCRT folder/zip, OpenSSH config, JSON; export JSON/ssh_config | — |
| Tools | Ping, TCP check, port scanner, DNS, which process holds a port, free port finder, JWT decoder | MobaXterm / secdash |
| Logging | Per session or global, timestamped lines, log viewer, scrollback export | SecureCRT |
| Layouts | Save/restore workspaces; the last one is restored at startup | SuperPuTTY |
| Palette | Ctrl+Shift+P to reach every session, tab, snippet, layout and action | Warp / VS Code |
| Knowledge base | Offline BM25 search over the built-in guide, troubleshooting, tunnels, PROD reference, your runbooks and AI-learned fixes | — |
| Documents | MOP / runbook generator: Notepad++ `.txt` (CRLF), `.pdf` (native), `.html` (print/Word), `.md`, `.sh`, `.ps1`; HTML dashboard reports | Sentinel export style |

## AI agent

- **Providers:** OpenRouter (400+ models, searchable picker with free/tools filters), OpenAI, Anthropic, Gemini, Azure OpenAI, xAI, Groq, DeepSeek, Mistral, Together, Perplexity, Fireworks, Cerebras, Ollama, LM Studio, and any OpenAI-compatible endpoint (same set as video-ai). Keys are DPAPI-encrypted, or read from `OPENROUTER_API_KEY` and the like.
- **Replies:** stream in with a Stop button and a "Thought process" section for reasoning models. A model that returns no text never leaves a blank bubble.
- **Network:** corporate proxy and CA bundle supported.
- **Tools (67):** sessions, folders and vault; tabs and UI; run approved commands in the visible terminal; run in parallel on many tabs; read the screen; wait for output; send keys; Kubernetes health sweep; pod logs with digest; find/tail/search logs; log digest (levels, top error signatures, error peaks); trace an ID across hosts or a namespace; SFTP; tunnels with `diagnose_tunnel` and `apply_tunnel_fix`; network tools; snippets, macros, scripts, layouts and settings; external launchers; knowledge base search/read/save; `create_mop`; HTML reports; JWT decode; notifications.
- **Safety:**
  - Three modes: Read-only, Ask before changes (default), and Auto (terminal commands and dangerous actions still ask).
  - Every command is classified safe, normal or dangerous. kubectl/helm/flux global flags such as `--context`/`-n` are understood.
  - Dangerous commands always show an approval card with the agent's reason, an impact list (for example "Restarts SSH daemon…" or "Deletes Kubernetes objects…") and an editable command.
  - The agent cannot change its own mode or keys.
  - Secrets are redacted before anything leaves the PC, and IMSI/MSISDN/IMEI become consistent pseudonyms.
- **Tunnel Doctor:** checks spec validity, SSH reachability/DNS/auth, sshd `AllowTcpForwarding`/`PermitOpen`/`PermitListen`/`GatewayPorts`, local and remote port conflicts (including the owning process), whether the destination is reachable from the server, ports listening on the server, bind address and firewall, and a live TCP/SOCKS end-to-end test. It recommends ports and config, and each fix shows its impact and needs your OK. sshd changes back up the config and run `sshd -t` before `reload`.
- **Literal commands:** MOP commands are always written out in full, with no shell variables.

## Themes (1.2.0)
Use ◐ in the toolbar, Settings → General, or the palette ("Theme: …"):
- **App themes:** Windows light (white, system colours), System (follows Windows light/dark), Windows dark, GitHub light, Midnight, Solarized light and dark, Dracula, Nord, High contrast and Matrix.
- **Terminal colours** are chosen separately: White (system colours), One Half Light, Campbell, PuTTY classic, Solarized, Dracula, Nord, High contrast, or match the app.
- Windows High Contrast mode is honoured automatically.

## AI chat like Claude (1.1.0)
- **Attach anything:** use 📎 or drag files onto the panel, paste a screenshot (Win+Shift+S, then Ctrl+V), or click ⊞ term to attach the terminal output. Logs, configs, PDF, Office files, zip/tar/gz and images all work.
- **Visible thinking:** each step shows a plain title, live status and timing. The run folds into "Worked for Xs · N actions".
- **Chat tools:** edit/resend, regenerate, history and export. Tables have TSV/CSV; code blocks have run/wrap/save/copy.
- **Beyond the terminal:** it can read files on your PC, search the web, take a screenshot, and sign in with OpenRouter.

## Real end-to-end tests
```
python tests/e2e/ui_sweep.py --out ui_out          # 48-step real UI sweep (no API key), screenshots + report
python tests/e2e/make_ui_report.py ui_out
sudo bash tests/e2e/setup_sshd.sh            # real OpenSSH on 127.0.0.1:2222 (forwarding on) and :2223 (off)
OPENROUTER_API_KEY=... python tests/e2e/run_e2e.py --out e2e_out --ui
python tests/e2e/make_report.py e2e_out      # e2e_out/index.html + screenshots/
```

## Command line

```
DVSynq.exe [--browser] [--port N] [--data-dir PATH] [--headless] [--smoke] [--selftest] [--version]
```

## Development

```
python -m pip install -r requirements-dev.txt
python -m pytest -q tests          # 23 tests: SSH/SFTP/tunnels/telnet/agent (mock LLM)/HTTP+WS API
python -m dvsynq --selftest     # 12 checks incl. end-to-end against an in-process SSH server
python -m dvsynq --browser
```

CI (`.github/workflows/build-windows.yml`) runs on `windows-latest`. It lints, tests, builds `DVSynq.exe` with PyInstaller, smoke-tests it, builds the Inno Setup installer and the zip with SHA256SUMS, and publishes the release on a `v*` tag.

## Layout

```
dvsynq/
  server.py          aiohttp REST + one multiplexed WebSocket, token auth, 127.0.0.1 only
  terminal_mgr.py    tabs, scrollback model, highlighting, logon actions, reconnect, logging, macros, exec
  transports.py      SSH (paramiko), Telnet, Raw, Serial, Local (winpty/pty)
  tunnels.py         -L/-R/-D (SOCKS5/4a) + tunnel manager
  tunnel_doctor.py   root-cause analysis + guided fixes
  ai/                llm.py (providers, streaming), agent.py (tools, approvals), policy.py (risk + impact),
                     privacy.py (masking, JWT), logtools.py (digest, trace merge)
  kb.py, kb/         offline knowledge base + built-in docs
  mop.py             MOP/runbook export (txt/md/html/pdf/sh/ps1)
  scripting.py       SecureCRT-style Python scripts
  importers.py       PuTTY / SuperPuTTY / MobaXterm / SecureCRT / ssh_config
  static/            index.html, app.js, app.css, vendored xterm.js 6 (works offline)
```
