<p align="center"><img src="../assets/dvsynq.png" width="110" alt="DVSynq AI logo"></p>

# DVSynq AI - User Guide

**Version 1.1.18 · Think. Connect. Command. · Developer: Dheeraj Vishwakarma ([LinkedIn](https://www.linkedin.com/in/dheeraj-vishwakarma-61350918))**

DVSynq AI is a Windows-native, local-first, AI-enabled intelligent terminal. It has everything SuperPuTTY does, the best features of
MobaXterm and SecureCRT, and an AI brain (DVSynq Brain) that turns plain English into literal commands and runs approval-gated operations (DVSynq Agents) on your hosts.

Every screenshot in this guide comes from the automated end-to-end tests of release 1.0.0 against real SSH servers, a real Kubernetes cluster and a live AI model.
The full set (224 screenshots) is in the [screenshot gallery](SCREENSHOTS.md).

---

## Contents

1. [Install, first start and upgrade from DheerTerm](#1-install-first-start-and-upgrade-from-dheerterm)
2. [The window at a glance](#2-the-window-at-a-glance)
3. [DVSynq Connect - sessions, folders, import, quick connect](#3-dvsynq-connect--sessions-folders-import-quick-connect)
4. [Terminals - tabs, views, broadcast, search, logging](#4-terminals--tabs-views-broadcast-search-logging)
   - [Tab colours](#tab-colours) · [Multi-tab command mode](#multi-tab-command-mode)
5. [Hot-button toolbar and Notepad++-style tools](#5-hot-button-toolbar-and-notepad-style-tools)
6. [DVSynq Transfer - SFTP and SCP](#6-dvsynq-transfer--sftp-and-scp)
7. [SSH tunnels and the Tunnel Doctor](#7-ssh-tunnels-and-the-tunnel-doctor)
8. [DVSynq Kube - Kubernetes](#8-dvsynq-kube--kubernetes)
9. [DVSynq Pulse - monitoring](#9-dvsynq-pulse--monitoring)
10. [DVSynq Brain and DVSynq Agents - the AI](#10-dvsynq-brain-and-dvsynq-agents--the-ai)
11. [DVSynq Insight - AI root cause analysis](#11-dvsynq-insight--ai-root-cause-analysis)
12. [DVSynq Memory - knowledge base (RAG) and command history](#12-dvsynq-memory--knowledge-base-rag-and-command-history)
13. [DVSynq Flow - snippets, macros, scripts](#13-dvsynq-flow--snippets-macros-scripts)
14. [DVSynq Vault - credentials](#14-dvsynq-vault--credentials)
15. [Documents and MOPs](#15-documents-and-mops)
16. [Workspace - docking, layouts, focus, reset](#16-workspace--docking-layouts-focus-reset)
17. [Themes and settings](#17-themes-and-settings)
18. [The `dvsynq` command line](#18-the-dvsynq-command-line)
19. [Configuration files and data folder](#19-configuration-files-and-data-folder)
20. [Keyboard shortcuts](#20-keyboard-shortcuts)
21. [Troubleshooting](#21-troubleshooting)
22. [How DVSynq is tested](#22-how-dvsynq-is-tested)

---

## 1. Install, first start and upgrade from DheerTerm

| You have | Do this |
|---|---|
| `DVSynq-Setup-<version>.exe` (recommended) | Run it. No admin rights needed; it installs to `%LOCALAPPDATA%\Programs\DVSynq`, adds Start-menu and desktop shortcuts, and (tick **Add the dvsynq command to PATH**) installs the `dvsynq` command line. |
| `DVSynq-Windows-<version>.zip` (portable) | Unzip it and double-click `DVSynq\DVSynq.exe`. Nothing is installed. |
| `DVSynq-BuildKit-<version>.zip` (source + bundled Python) | Unzip it. `Build_EXE.bat` builds the app folder `dist\DVSynq\` (tests included) and `Run_DVSynq.bat` runs it. No Python install, venv, pip or internet is needed. |
| The app does not open | Start menu -> **DVSynq AI (debug start - shows errors)**, or run `DVSynq_Debug.bat`. It shows every message and the start-up log. |

Download from the [latest release](https://github.com/dheer629/DVSynq/releases/latest) and compare with `SHA256SUMS.txt`:

```powershell
Get-FileHash .\DVSynq-Setup-1.1.18.exe -Algorithm SHA256
```

**Check an install:** Start menu -> *DVSynq AI self test*, or `DVSynq.exe --smoke` (exit code 0 = all checks pass).

**Upgrading from DheerTerm.** The installer replaces DheerTerm (same product id) and removes its old shortcuts. On first start DVSynq copies
`%APPDATA%\DheerTerm` to `%APPDATA%\DVSynq` - sessions, folders, vault identities, saved passwords, tunnels, snippets, macros, knowledge base,
conversations, logs and settings. The DheerTerm folder is left untouched, so you can roll back. A `MIGRATED_FROM.txt` file records the copy.
The old default theme switches to the DVSynq brand theme; every other setting is kept.

![Migration evidence](screenshots/01-dvsynq-brand-modules-cli/s06-migration-dheerterm-data-dvsynq-sessions-settings-kb-on-first-start-evidence-car.jpg)

**First start - the home screen** shows the logo, tagline, one chip per module (click a chip to open it) and the developer's LinkedIn button.

![DVSynq AI home screen](screenshots/01-dvsynq-brand-modules-cli/s01-brand-home-screen-dvsynq-ai-logo-tagline-10-modules-developer.jpg)

---

## 2. The window at a glance

DVSynq opens in a **minimal look, like SuperPuTTY**: a menu bar, quick connect, the sessions tree and your terminals. Everything else is in the menus.

![Minimal look - File menu](@01/m_minimal)

| Menu (keyboard) | What is in it |
|---|---|
| **File** (Alt+F) | New session, quick connect, **Import sessions / restore configuration**, **Export configuration**, credential vault, layouts, session logs, save output, data folder, Settings |
| **Edit** (Alt+E) | Copy, paste, select all, find in this tab / all tabs, bookmarks, copy all output, clear scrollback, send Ctrl+C |
| **View** (Alt+V) | **Minimal look / Quick-access toolbar** (Ctrl+F1), show or hide any panel (Transfer, Kube, Pulse, Memory, Documents) and bar (hot-button toolbar, button bar, command bar), tabs / grid / split, focus, reset view, theme |
| **Session** (Alt+S) | New, duplicate, reconnect, rename, tab colour, save as session, file transfer, record macro, logging, close |
| **Tools** (Alt+T) | Find in all tabs, filter lines, compare tabs, text workbench, regex, multi-tab mode, MultiExec, tunnels, network tools, JWT, scripts, MOPs, command palette |
| **AI** (Alt+A) | DVSynq Brain, explain selection, diagnose the active tab, Insight, AI settings |
| **Window** (Alt+W) | Tabs / grid / split, next / previous tab, close all, the list of open tabs (Alt+1..9) |
| **Help** (Alt+H, F1) | User guide, shortcuts, command palette, releases on GitHub, data and log folder, **About** |

In an open menu, the arrow keys move between items and menus, Enter runs an item and Esc closes the menu.
**Quick-access toolbar:** click **▾ Toolbar** (top right), press **Ctrl+F1**, or double-click the empty part of the menu bar. A second row opens under the menus with every quick-access button (Import, Export, layouts, palette, Brain, Transfer, Kube, Pulse, Memory, Docs), and the hot-button toolbar appears. **▴** (or Ctrl+F1 again) minimises it, like a ribbon.

![Quick-access toolbar expanded](@01/m_quick)

The developer's name and LinkedIn are under **Help -> About**.

| Area | What it holds |
|---|---|
| **Toolbar** (top) | Logo (click: About), menu bar, protocol + quick connect. In the full toolbar there are also: view buttons, MultiExec, **Import / Export**, View menu, focus, reset view, layouts, palette, theme, settings, and the module buttons **Brain, Transfer, Kube, Pulse, Memory, Docs**. |
| **Left dock** | **Connect** (sessions), **Tunnels**, **Flow** (snippets, macros, scripts), **Tools** (Vault, Insight, network tools, JWT, logs, MOPs, About). |
| **Centre** | Terminal tabs, the hot-button toolbar above them, the button bar and the command bar below. |
| **Right dock** | Brain, Transfer, Kube, Pulse, Memory, Documents (any panel can be moved anywhere - see [Workspace](#16-workspace--docking-layouts-focus-reset)). |
| **Status bar** | Active tab, connection, latency, bytes in/out, AI model and mode, version, tagline, developer link. |

**About DVSynq** (click the logo) shows the product ecosystem - click a row to open that module - and the identity of your install
(executable, CLI, `dvsynq.yaml` path, `dvsynq.db` with its command count, brand colours).

![About DVSynq AI and the product ecosystem](screenshots/01-dvsynq-brand-modules-cli/s03-brand-about-dialog-product-ecosystem-table-identity-linkedin.jpg)

| Module | Brand name | Capabilities |
|---|---|---|
| Main application | DVSynq | Intelligent terminal |
| AI assistant | DVSynq Brain | Natural language to CLI |
| SSH manager | DVSynq Connect | Multi-session management |
| File manager | DVSynq Transfer | SFTP and SCP |
| Kubernetes | DVSynq Kube | Cluster management |
| Automation | DVSynq Flow | Workflow automation |
| Monitoring | DVSynq Pulse | Infrastructure monitoring |
| Troubleshooting | DVSynq Insight | AI root cause analysis |
| Credential manager | DVSynq Vault | Secure credential storage |
| Knowledge base | DVSynq Memory | Local RAG and command history |
| AI agents | DVSynq Agents | Assisted operations |

![Ecosystem rows open their module](screenshots/01-dvsynq-brand-modules-cli/s04-brand-ecosystem-rows-open-their-module-module-names-on-every-panel.jpg)

---

## 3. DVSynq Connect - sessions, folders, import, quick connect

### Saved sessions
**New session:** `+` in the Connect panel or **Ctrl+Shift+N**. Use `/` in *Folder* for nesting, e.g. `PROD/ALPHA`.

- **General:** name, folder, protocol (SSH, Telnet, Raw, Serial, local shell, RDP, VNC), host, port, username, colour, notes.
- **Credentials:** auth (auto / password / key / agent-Pageant), key file (OpenSSH/PEM; convert `.ppk` with PuTTYgen), *save password* (encrypted with Windows DPAPI), vault identity, jump host (another saved SSH session).
- **Advanced:** logon actions (SecureCRT-style expect/send pairs), startup commands (one per line), SSH tunnels started with the session, X11 forwarding, agent forwarding, auto-reconnect, keep-alive, session logging, keyword highlighting, terminal type, encoding, environment.

![New session editor](screenshots/03-terminal-sessions-workspace/s05a-new-session-editor-password-logon-action-startup-command-logging-session-editor.jpg)

Double-click a session to connect; logon actions and startup commands run, and the tab turns green.

![Connect with logon actions and startup commands](screenshots/03-terminal-sessions-workspace/s07-connect-double-click-logon-actions-startup-commands.jpg)

![Sessions by folder, ALPHA9 connected](screenshots/01-dvsynq-brand-modules-cli/s08-dvsynq-connect-sessions-by-folder-open-alpha9-over-ssh.jpg)

Right-click a session for: Connect, Edit, Duplicate, Delete, Move to folder, Open in PuTTY/WinSCP, Copy as ssh command.

![Session context menu](screenshots/03-terminal-sessions-workspace/s38-session-context-menu-delete.jpg)

### Quick connect
Type `user@host:port` in the toolbar box (**Ctrl+Shift+T**) and press Enter. Other protocols: `telnet://host:23`, `raw://host:7000`,
`serial://COM3@115200`, `local://`. Tick **save** to keep it as a session. Without a saved password you are prompted (never echoed).

![Quick connect with password prompt](screenshots/03-terminal-sessions-workspace/s10-quick-connect-user-host-port-with-password-prompt.jpg)

### Import
Tools -> **Import / restore**. Sources:

- PuTTY saved sessions (Windows registry) or a PuTTY `.reg` export - including port forwards, X11, agent forwarding, proxy, serial settings.
- SuperPuTTY `Sessions.XML` (folders kept; sessions that load a PuTTY saved session inherit its tunnels and key; `ExtraArgs` `-L/-R/-D` are converted).
- MobaXterm `.mxtsessions` / `MobaXterm.ini`, SecureCRT Sessions folder or a zip of it, OpenSSH `~/.ssh/config` (with `LocalForward`/`RemoteForward`/`DynamicForward`).

![Import dialog](screenshots/05-import-and-tunnels/s01a-import-superputty-sessions-xml-putty-reg-together-tools-import-import-dialog.jpg)

![Imported fields mapped correctly](screenshots/05-import-and-tunnels/s02-imported-fields-mapped-correctly-folders-ports-forwards-keepalive-proxy-serial.jpg)

![Imported tunnels in the session editor](screenshots/05-import-and-tunnels/s03a-session-editor-shows-the-imported-tunnels-session-editor-tunnels.jpg)

### Export and import the configuration (move to a new PC, share, back up)

Tools -> **Export config** saves one file, `DVSynq-config-<date>-<time>.json`, to your **Downloads** folder.
The dialog then shows its path and has an **Open folder** button.

| Part | What is in it |
|---|---|
| Sessions and folders | every session with its folder, tunnels, jump host, colour and options; empty folders too |
| Credential vault | identities (user, auth, key file); sessions keep pointing at them |
| Tunnels | saved tunnels, still linked to their session |
| Snippets | snippets, including the pinned hot buttons |
| Recorded macros, saved layouts | as saved |
| Settings | everything from `dvsynq.yaml`: theme, fonts, tab colours, AI provider/model, mode, ... |

- **Passwords and API keys are never written in plain text.** They are left out unless you tick *Include saved passwords and API keys*.
  They are then encrypted with your passphrase (PBKDF2-SHA256, 600,000 rounds, plus Fernet/AES), so the file is safe to keep or mail.
- The dialog also has *sessions only (JSON)* and *OpenSSH config* exports.

![Export configuration](screenshots/01-dvsynq-brand-modules-cli/s43-configuration-export-everything-to-one-file-passwords-encrypted-with-a-passphras.jpg)

Tools -> **Import / restore** -> *DVSynq configuration*: pick the file. A summary of what it holds is shown before anything changes.

- **Merge** keeps your own sessions. Sessions with the same folder and name are updated, not duplicated, and running the import again changes nothing.
- **Replace** makes the configuration exactly the file's.
- If the file has encrypted passwords, type its passphrase. A wrong passphrase imports nothing, or you can choose to import without the passwords.
- Your current configuration is always saved first to `%APPDATA%\DVSynq\backups\dvsynq-config-<time>-before-import.json`.
  To undo an import, import that file with **Replace**.

![Import configuration](screenshots/01-dvsynq-brand-modules-cli/s44-configuration-import-preview-wrong-passphrase-refused-merge-restores-sessions-pa.jpg)

From the command line:

```
dvsynq config --export D:\backup\dvsynq-config.json --passphrase "my pass phrase"
dvsynq config --import D:\backup\dvsynq-config.json --passphrase "my pass phrase"
dvsynq config --import D:\backup\dvsynq-config.json --replace
dvsynq config --import D:\backup\dvsynq-config.json --skip-secrets
```

![dvsynq config --export / --import](screenshots/01-dvsynq-brand-modules-cli/s45-cli-dvsynq-config-export-import-move-to-a-new-pc-console-output.jpg)

![Import SuperPuTTY Sessions.XML](screenshots/03-terminal-sessions-workspace/s03-import-superputty-sessions-xml.jpg)

![Import OpenSSH config with LocalForward](screenshots/03-terminal-sessions-workspace/s04-import-openssh-config-with-localforward.jpg)

---

### Connecting (PuTTY-style)

Double-click a session, or use quick connect, and the terminal opens straight away. If the session has no user name, the terminal asks **`login as:`**.
If the server wants a password, it asks **`user@host's password:`**; type it and press Enter. Nothing is echoed. A wrong password prints "Access denied" and asks again, up to 3 tries.
Ctrl+C cancels, and Enter on a closed tab reconnects. To skip the prompts, save the user name, the password (DPAPI-encrypted) or a key in the session or in the credential vault.
Nothing else starts on connect: the Transfer panel opens only when you open it (Settings can make it open automatically).

### Session settings (PuTTY Configuration)
Right-click a session or a tab and choose **Change Settings…** (or press **Ctrl+Shift+O** on an open tab). The window
has PuTTY's category tree: Session (with the Saved Sessions list: Load / Save / Delete), Logging, Terminal, Keyboard,
Bell, Features, Window, Appearance, Behaviour, Translation, Selection, Colours, Connection, Data, Proxy, SSH,
Kex & Cipher, Host keys, Auth, X11, Tunnels, Serial, Telnet / Raw, Local shell and Automation.

- On an open tab, **Apply** changes fonts, colours and size at once, and starts or stops port forwards on the live
  connection. Other connection settings apply the next time you connect.
- **Tunnels**: type a source port and a destination, choose Local, Remote or Dynamic, then click **Add**, as in PuTTY.
- **Proxy → Test proxy now** shows whether the proxy is reachable and which session provides it.
- **Proxy → Connect this session first** names the session whose tunnel provides this session's proxy, for example
  the gateway session with D1080. Left on *Automatic*, DVSynq finds it.
- **Check tunnels** (tab menu, Session menu or **Ctrl+Shift+U**) tests the proxy and every forward through the server.

## 4. Terminals - tabs, views, broadcast, search, logging

- **Views:** tabs, grid (**Ctrl+Shift+G**), split vertical, split horizontal.

![Views](screenshots/03-terminal-sessions-workspace/s11-views-grid-split-vertical-split-horizontal.jpg)

![Grid view](screenshots/03-terminal-sessions-workspace/s11gr-view-grid.jpg)

- **Command bar** (bottom): type a command and press Enter to send it to the *active*, *selected* (ticked) or *all* tabs. Up/Down recall history.
  Start with `#` to have DVSynq Brain write the command for you (it is placed in the bar, never run automatically).

![Command bar broadcast to selected tabs](screenshots/03-terminal-sessions-workspace/s12-command-bar-broadcast-to-selected-tabs.jpg)

- **MultiExec** (**Ctrl+Shift+M**): keystrokes are mirrored into every ticked tab (MobaXterm style).

![MultiExec mirrored typing](screenshots/03-terminal-sessions-workspace/s13-multiexec-mobaxterm-style-mirrored-typing.jpg)

- **Keyword highlighting:** errors red, warnings yellow, success green, IPs cyan (rules editable in Settings).

![Keyword highlighting on a real log](screenshots/03-terminal-sessions-workspace/s08-keyword-highlighting-on-a-real-log.jpg)

- **Find in scrollback** (**Ctrl+Shift+F**), copy (**Ctrl+Shift+C**), paste (**Ctrl+Shift+V**), font size (**Ctrl + / Ctrl -**), next/previous tab (**Ctrl+Tab / Ctrl+Shift+Tab**).

![Find in scrollback](screenshots/03-terminal-sessions-workspace/s16-find-in-scrollback-ctrl-shift-f.jpg)

- **Session logging** to `%APPDATA%\DVSynq\logs` with timestamps; Tools -> *Session logs* opens the viewer (with "analyse with AI").

![Session logging and log viewer](screenshots/03-terminal-sessions-workspace/s18-session-logging-log-viewer.jpg)

- **Tab menu:** duplicate (**Ctrl+Shift+D**), reconnect, rename, colour, start/stop log, record macro, save as session, close (**Ctrl+Shift+W**).

![Duplicate tab and reconnect](screenshots/03-terminal-sessions-workspace/s36-duplicate-tab-reconnect.jpg)


### Tab colours

Every tab gets its **own colour**: the tab itself, a coloured frame around its terminal, the pane header in grid and split views,
the chip in the status bar, its chip in the multi-tab bar and its card in Multi-run. The 8 most distinct hues are used first, and no two
open tabs share a colour while a free one exists, so ALPHA9, BRAVO9, CHARLIE9 and DELTA9 never look alike. Tab numbers are shown and **Alt+1 … Alt+9** jumps to them.

![Every tab its own colour](screenshots/01-dvsynq-brand-modules-cli/s22-tab-colours-every-tab-its-own-colour-tab-terminal-frame-status-bar-alt-number.jpg)

- Tab menu (right-click a tab) -> **Colour…**: 16 swatches, a custom colour, **Auto** (the next free colour) or no colour.
- Settings -> General -> **Tab colours**: *Every tab its own colour* (default), *One colour per site folder* (all `PROD/ALPHA` tabs alike), or *Off*.
- A colour set on a saved session (session editor -> Tab color) always wins.

![Tab colour picker](screenshots/01-dvsynq-brand-modules-cli/m_colour-tab-colour-picker-swatches-custom-auto-none.jpg)

### Multi-tab command mode

Press **Ctrl+Shift+B** (or **⧉ Multi-tab** at the left of the command bar). A bar opens above the command bar:

| Control | What it does |
|---|---|
| Coloured chips | One per tab; click to include or exclude it (Alt+click jumps to the tab). Ticking a tab's checkbox does the same. |
| **Site folder…** | Selects every open tab of a folder: `PROD` (all sites), `PROD/ALPHA`, ... |
| **All / None / Invert** | Quick selection (only connected tabs count). |
| **Type** | Enter **types** the command into every selected terminal, as if you typed it in each one (interactive tools, menus, sudo prompts). |
| **Collect** | Enter **runs** the command on every selected tab in parallel on the SSH exec channel (nothing is typed into the terminals) and shows the results side by side in the **Multi-run** panel. |

The colour stripes at the right of the command bar show exactly where Enter will go.

![Type mode: one command typed into 3 terminals](screenshots/01-dvsynq-brand-modules-cli/s24-multi-tab-mode-type-one-command-typed-into-3-selected-terminals-grid-view-colour.jpg)

**Multi-run panel:** one card per tab in the tab's colour, with exit code and time. Lines that differ from the first tab are highlighted, so for
the same file on four sites the differences stand out. *Differences only* hides identical lines. **Copy** and **Save** export all results.
**Compare with Brain** asks DVSynq Brain to explain the differences and say which site looks wrong. Double-click a card to open that tab.

![Collect mode: results side by side, differences highlighted](screenshots/01-dvsynq-brand-modules-cli/s25-multi-tab-mode-collect-one-command-on-3-site-tabs-results-side-by-side-differenc.jpg)

**Safety:** a dangerous command (service restarts, deletes, reboots, ...) sent to several tabs always shows a confirmation with its impact and
the exact target tabs. Cancel and nothing runs anywhere.

![Dangerous command on several tabs](screenshots/01-dvsynq-brand-modules-cli/m_danger-multi-tab-mode-dangerous-command-needs-confirmation-with-impact.jpg)

**With DVSynq Brain:** in multi-tab mode, start the command bar with `#` - *"# compare the site config"* - and Brain runs on exactly
the selected tabs, compares the results and fills the Multi-run panel. You can also just ask Brain: *"select the ALPHA and DELTA tabs and compare their
roles"*, *"run df -h on all PROD/ALPHA tabs"*. Brain can tick tabs and switch the bar between Type and Collect for you.

![Brain on the selected tabs](screenshots/01-dvsynq-brand-modules-cli/s27-multi-tab-with-dvsynq-brain-on-selected-tabs-brain-selects-tabs-and-runs-side-by.jpg)

Example (Collect, four site tabs selected):

```bash
grep -E 'role|file_mediation|tls_min_version' /home/prod/app.conf
kubectl --context alpha9-11-k8s1-oidc -n alpha9-prod-app-1131 get pods --no-headers | grep -vE 'Running|Completed'
```

Every multi-tab send is kept in DVSynq Memory's command history (source *multitab* or *multirun*).

---

## 5. Hot-button toolbar and Notepad++-style tools

The toolbar above the terminals gives one-click access to the most used actions.

![Hot-button toolbar](screenshots/03-terminal-sessions-workspace/s39-hot-button-toolbar-above-the-terminals.jpg)

| Tool | Shortcut | What it does |
|---|---|---|
| Find in all tabs | Ctrl+Shift+H | Regex/case/whole-word search across every tab; results in a Notepad++-style **Search results** panel - click a line to jump. |
| Mark all / bookmarks | Ctrl+F2, F2 | Highlight every match; jump between bookmarked lines. |
| Filter lines | Ctrl+Shift+L | grep the output (invert, context lines), copy/save/ask AI. |
| Compare tabs | Ctrl+Shift+K | Side-by-side diff of two tabs (e.g. the same `kubectl` on ALPHA and BRAVO). |
| Text workbench | Ctrl+Shift+Y | Sort, dedupe, JSON/YAML pretty, Base64, JWT, epoch, extract IPs/pods/errors, regex replace; opens and saves Notepad++ files in any encoding/EOL. |
| Regex tester | - | Live matches and groups; save or copy output. |
| Explain selection | Ctrl+Shift+E | DVSynq Brain explains the selected output. |

![Find in all tabs - search results panel](screenshots/03-terminal-sessions-workspace/s40-find-in-all-tabs-search-results-panel-notepad-style.jpg)

![Mark all and bookmarks](screenshots/03-terminal-sessions-workspace/s41-mark-all-bookmarks-ctrl-f2-f2.jpg)

![Filter lines](screenshots/03-terminal-sessions-workspace/s42a-filter-lines-grep-the-output-invert-context-filter-lines.jpg)

![Compare two tabs](screenshots/03-terminal-sessions-workspace/s43a-compare-two-tabs-side-by-side-compare-tabs.jpg)

![Text workbench](screenshots/03-terminal-sessions-workspace/s44a-text-workbench-notepad-textfx-style-tools-text-workbench.jpg)

![Regex tester](screenshots/03-terminal-sessions-workspace/s45a-regex-tester-save-copy-output-regex-tester.jpg)

---

## 6. DVSynq Transfer - SFTP and SCP

Open **Transfer** (or **Ctrl+Shift+S**). It works like **WinSCP**: **Local** (this PC) on the left and **Remote** (the active SSH tab's host)
on the right, each with its own path bar, Up, Refresh and New folder. **⇔ Wide view** docks Transfer full-width at the bottom; in a narrow
panel the two sides stack.

![WinSCP-style dual pane, wide view](screenshots/01-dvsynq-brand-modules-cli/s36-dvsynq-transfer-winscp-style-dual-pane-local-this-pc-remote-wide-view.jpg)

| Action | How |
|---|---|
| Browse | Double-click a folder; **↑** or Backspace goes up; type a path and press Enter. Local **Places…** has Home, Desktop, Downloads, Documents and every drive. |
| Select | Click; **Ctrl+click** adds an item, **Shift+click** selects a range, **Ctrl+A** selects all. |
| Upload | Drag local files/folders onto Remote, or **Upload →**, or **F5** in the Local pane, or double-click a local file. |
| Download | Drag remote files/folders onto Local, or **← Download**, or **F5** in the Remote pane, or double-click a remote file. |
| Into a sub-folder | Drop onto a folder **row** instead of the empty list. |
| From Windows Explorer | Drop files onto **Remote** to upload them, or onto **Local** to copy them into that folder. |
| Out to Explorer / desktop | Drag a remote file out of the window. |
| Folders | Copied **recursively** in both directions. |
| Existing files | Never overwritten silently: you get a list and an *Overwrite?* question. |
| Rename / delete / chmod / edit | Row buttons on either side (Remote also has the editor, `tail -f` and *Analyze with AI*). |

The **transfer queue** under the panes shows each job: direction, files, folders, size, time and protocol.

![Drag a local folder onto Remote - recursive upload](screenshots/01-dvsynq-brand-modules-cli/s37-dvsynq-transfer-drag-a-local-folder-onto-remote-recursive-upload.jpg)

![Drag remote items onto Local - download](screenshots/01-dvsynq-brand-modules-cli/s38-dvsynq-transfer-drag-a-remote-file-folder-onto-local-download-folder-row-targets.jpg)

![Multi-select, Upload, overwrite confirmation, F5](screenshots/01-dvsynq-brand-modules-cli/s39-dvsynq-transfer-multi-select-upload-overwrite-confirm-f5.jpg)

**Protocol:** the selector at the top has three modes.

| Mode | Behaviour |
|---|---|
| **Auto** (default) | SFTP; if the server has no SFTP subsystem it falls back to SCP automatically and remembers it for that connection. |
| **SFTP** | SFTP only. |
| **SCP** | SCP only (listing via `ls` on the exec channel). |

Everything works in both protocols, including recursive folder copies.

![Folder download over SCP from a host without SFTP](screenshots/01-dvsynq-brand-modules-cli/s41-dvsynq-transfer-folder-download-by-drag-on-the-host-without-sftp-scp.jpg)

![SFTP upload and download](screenshots/01-dvsynq-brand-modules-cli/s09-dvsynq-transfer-sftp-upload-download-byte-identical.jpg)

![SCP mode](screenshots/01-dvsynq-brand-modules-cli/s10-dvsynq-transfer-scp-mode-list-upload-download-mkdir-move-edit-delete.jpg)

![Host without SFTP - automatic SCP fallback](screenshots/01-dvsynq-brand-modules-cli/s11-dvsynq-transfer-host-without-sftp-subsystem-automatic-scp-fallback.jpg)

**With DVSynq Brain:** *"download /var/log/app from ALPHA9 to my Downloads"* or *"upload C:\Temp\fix.yaml to /home/opsuser"*. Brain uses
`transfer_files` (approval-gated like any change) and opens Transfer to show the result.

![Brain transfers a folder](screenshots/01-dvsynq-brand-modules-cli/s42-dvsynq-transfer-with-dvsynq-brain-transfer-files.jpg)

Every transfer is recorded in the command history (source *transfer*). CLI: `dvsynq sftp ALPHA9 get|put ...` (see [the CLI](#18-the-dvsynq-command-line)).

---|---|
| **Auto** (default) | SFTP; if the server has no SFTP subsystem it falls back to SCP automatically and remembers it for that connection. |
| **SFTP** | SFTP only. |
| **SCP** | SCP only (listing via `ls` on the exec channel). |

Everything works in both protocols: browse, upload (button or drag and drop), download, new folder, rename/move, delete, chmod, the remote editor (Ctrl+S saves), `tail -f` in the terminal, and "analyse with AI".

![SFTP upload and download](screenshots/01-dvsynq-brand-modules-cli/s09-dvsynq-transfer-sftp-upload-download-byte-identical.jpg)

![SCP mode](screenshots/01-dvsynq-brand-modules-cli/s10-dvsynq-transfer-scp-mode-list-upload-download-mkdir-move-edit-delete.jpg)

![Host without SFTP - automatic SCP fallback](screenshots/01-dvsynq-brand-modules-cli/s11-dvsynq-transfer-host-without-sftp-subsystem-automatic-scp-fallback.jpg)

![SFTP remote editor, rename, delete](screenshots/03-terminal-sessions-workspace/s20-sftp-remote-editor-rename-delete.jpg)

Every transfer operation is recorded in the command history (source *transfer*).

---

## 7. SSH tunnels and the Tunnel Doctor

**Tunnels** panel -> `+`: local (`-L`), remote (`-R`) or dynamic SOCKS5 (`-D`), listen host/port (*Find free port*), destination, via which session,
auto-start. Tunnels in a session start when the session connects.

![Create a -L tunnel](screenshots/03-terminal-sessions-workspace/s21-create-l-tunnel-in-the-ui-find-free-port.jpg)

![SOCKS5 -D tunnel](screenshots/03-terminal-sessions-workspace/s22-create-socks5-d-tunnel.jpg)

![Tunnel manager overview](screenshots/03-terminal-sessions-workspace/s25-tunnel-manager-overview.jpg)

**Tunnel Doctor** (DVSynq Insight) diagnoses a failing tunnel: local port already in use (and by which process), destination unreachable,
`AllowTcpForwarding no` / `PermitOpen` on the server, firewall, wrong bind address. It proposes fixes with their impact; nothing changes until you click **Apply fix**.

![Tunnel Doctor on a real hardened sshd](screenshots/03-terminal-sessions-workspace/s23-tunnel-doctor-on-real-hardened-sshd-allowtcpforwarding-no.jpg)

![Tunnel Doctor - port in use, apply fix](screenshots/03-terminal-sessions-workspace/s24-tunnel-doctor-port-in-use-apply-fix.jpg)

![Imported PuTTY tunnels carry real traffic](screenshots/05-import-and-tunnels/s04-putty-session-l-d-socks5-r-tunnels-carry-real-traffic.jpg)

---

## 8. DVSynq Kube - Kubernetes

Open **Kube**. It runs on the **active tab** - any host where `kubectl` works (your director host, a jump host with OIDC kubeconfig, WSL).
Fill **context** (optional) and **namespace** (empty = all namespaces), then click an action. The literal command is shown above the output and
saved to the command history, ready to copy into a runbook.

| Read-only actions (run on the SSH exec channel, nothing is typed into your terminal) |
|---|
| Health sweep · Nodes · Pods · Not running · Restarting · Warnings · Top pods · Deployments · Services · PVCs · Logs · Prev. logs · Describe · Contexts |

The **health sweep** runs nodes, not-running pods, restarts > 3, warning events, top pods, unbound PVCs, failed Helm releases and Flux
objects that are not ready, with a summary line.

![Kube health sweep and pods on a real cluster](screenshots/01-dvsynq-brand-modules-cli/s12-dvsynq-kube-health-sweep-pods-real-kind-cluster.jpg)

Double-click a pod name in the output to select it, then **Prev. logs** shows why the last container crashed. If the container runtime has already
discarded the previous log (common in CrashLoopBackOff), Kube shows the current container's log, which holds the last crash, and says so.

![Previous logs of the crash-looping pod](screenshots/01-dvsynq-brand-modules-cli/s13-dvsynq-kube-previous-logs-of-the-crash-looping-pod-root-cause.jpg)

**Changing actions** - *Rollout restart*, *Delete pod*, *Scale* - are only **typed** into the terminal for you to review and press Enter.
DVSynq never runs them silently. Names are validated, so nothing can be injected.

![Changing actions are typed for review](screenshots/01-dvsynq-brand-modules-cli/s14-dvsynq-kube-changing-actions-are-typed-for-review-never-run-injection-refused.jpg)

Example commands Kube shows (literal, per site):

```bash
kubectl --context alpha9-11-k8s1-oidc get pods -n alpha9-prod-app-1131 -o wide
kubectl --context alpha9-11-k8s1-oidc -n alpha9-prod-app-1131 logs app-fm-fileserver6-7d9f5 --all-containers --timestamps --previous --tail=300
kubectl --context charlie9-11-k8s1-oidc get events -n charlie9-prod-app-1131 --field-selector type=Warning --sort-by=.lastTimestamp
```

**Ask Brain** sends the result to DVSynq Brain for root cause and literal fixes. CLI: [`dvsynq kube`](#18-the-dvsynq-command-line).

---

## 9. DVSynq Pulse - monitoring

Open **Pulse**. Every open tab is probed **read-only on the SSH exec channel** (nothing appears in your terminal): load per CPU, memory used,
disk use of `/` and `/var`, uptime, failed systemd units, hostname, plus link latency. Tunnels are listed with their state.

| Level | Load per CPU | Memory | Disk |
|---|---|---|---|
| ok | below 1.0 | below 85 % | below 85 % |
| warn | 1.0 or more | 85 % or more | 85 % or more (or any failed unit) |
| crit | 2.0 or more | 95 % or more | 95 % or more |

Pulse refreshes every 30 s while visible (*auto*), or click **Probe now**. Click a card to open that tab. **Insight** asks DVSynq Brain for the root
cause of every host that is not OK.

![Pulse - values checked against /proc and df on the host](screenshots/01-dvsynq-brand-modules-cli/s15-dvsynq-pulse-host-health-checked-against-proc-and-df-on-the-host.jpg)

![Pulse thresholds](screenshots/01-dvsynq-brand-modules-cli/s16-dvsynq-pulse-thresholds-warn-crit-and-failed-units-evidence-card.jpg)

CLI: `dvsynq monitor ALPHA9 BRAVO9 --watch 30`.

---

## 10. DVSynq Brain and DVSynq Agents - the AI

### Set up a provider
Settings -> **AI**: pick a provider and paste its API key (stored encrypted, never in `dvsynq.yaml`), or click **Sign in with OpenRouter**. Model **auto**
picks the best live tool-capable model from the provider's catalogue and switches automatically if a provider retires a model.
16 providers: OpenRouter, OpenAI, Anthropic, Google Gemini, Groq, DeepSeek, Mistral, xAI, Together, Perplexity, Fireworks, Cerebras, Azure OpenAI,
Ollama and LM Studio (local, no key), and any OpenAI-compatible custom endpoint. **Test connection** checks the key and model.

![AI providers and OpenRouter sign-in](screenshots/03-terminal-sessions-workspace/s35-settings-ai-providers-openrouter-sign-in.jpg)

![16-provider matrix](screenshots/04-ai-helpers/s02-provider-matrix-16-providers-test-connection-auth-headers.jpg)

### Ask
Open **Brain** (**Ctrl+Shift+A**) and ask in plain English: *"why are my pods restarting on ALPHA9?"*, *"my tunnel to 6443 fails - fix it"*,
*"compare fileserver6 config on ALPHA9 and BRAVO9"*, *"make a MOP of what we did"*. Brain reads screens, runs commands, traces logs, opens sessions,
manages tunnels, SFTP, the knowledge base and the UI itself - showing each step in a timeline.

![Brain working live](screenshots/02-live-ai-model/ui2-dvsynq-brain-working-live-streaming-tool-steps.jpg)

![Answer with the agent timeline expanded](screenshots/02-live-ai-model/ui4-answer-with-the-agent-timeline-expanded.jpg)

**Attach anything:** 📎, drag and drop, or paste a screenshot (Ctrl+V) - logs, images (vision models see them; text-only models get local OCR text),
PDF, DOCX, XLSX, PPTX, ZIP of configs, the terminal's own output (**⊞ term**).

![Attachments ready](screenshots/02-live-ai-model/ui1-attachments-ready-screenshot-log-in-the-brain-panel.jpg)

![Attachments: image, log and text-only model fallback](screenshots/04-ai-helpers/s09-attachments-image-log-and-text-only-model-fallback.jpg)

## DVSynq AI 1.1.19

- Use **− / +** or **Ctrl − / Ctrl +** on the active tab. Choose a fixed-width font, toggle **B**, *I* or underline, or use **Reset** to restore the session settings. These changes last for the life of the tab.
- **Page view** opens a read-only snapshot of selected text or up to 5,000 recent rows. Choose a reading font such as Segoe UI, Aptos or Arial. Copy text or close the page to return to the live terminal. Font availability depends on the PC.
- In Brain, click a spelling suggestion to replace one word. English suggestions run locally using a frequency list derived from pyspellchecker 0.9.1 (MIT, see `dvsynq/static/vendor/spelling-LICENSE.txt`). Drafts are never silently rewritten by this feature.
- AI shell commands require approval in every mode. Check the target list before approving. Edits trigger a fresh review. A command runs once per approved terminal using its current shell and working directory. Output combines stdout and stderr. The terminal may show an exit-status marker. If a command times out, check the tab before considering a retry.
- Read-only still blocks changes. Auto and console `--yes` apply only to eligible non-terminal operations. Use an interactive console to approve terminal commands. Manual typing, background monitoring and file transfers retain their existing workflows.

### DVSynq Agents - approval modes
| Mode | What Brain may do |
|---|---|
| **Read-only** | Only safe reads; any change is refused. |
| **Ask before changes** (default) | Shell commands and changes require an approval card with the exact command, the reason and its impact. |
| **Auto** | Shell commands and **dangerous** actions (restarts, deletes, `rm -rf`, service stops, reboots...) always ask. |

You can edit the command in the card before approving. Rejected commands are never run.

![Dangerous command approval card](screenshots/02-live-ai-model/ui5-dangerous-command-approval-card-with-impact-warning.jpg)

![Approval modes](screenshots/04-ai-helpers/s08-approval-modes-readonly-ask-reject-approve-auto-dangerous.jpg)

**Privacy:** subscriber identifiers (IMSI/MSISDN/IMEI...) are masked before anything leaves your PC (toggle in Settings).

![Privacy masking](screenshots/04-ai-helpers/s10-privacy-masking-on-off.jpg)

### AI helpers everywhere
Diagnose tab, Explain selection, Analyse search results, AI in Filter lines and Compare tabs, `#` natural-language-to-command in the command bar,
quick chips (K8s health, Analyze screen, Tunnel doctor, MOP), conversation history, export (MD/TXT/JSON), regenerate, Stop.

![Diagnose tab](screenshots/04-ai-helpers/s03-ai-helper-diagnose-tab-openrouter-streaming-ask-mode.jpg)

![Natural language to command](screenshots/04-ai-helpers/s07-ai-helper-natural-language-command-ollama-no-key.jpg)

![Conversation history, export and Stop](screenshots/04-ai-helpers/s13-conversation-history-export-stop.jpg)

### Live-model proof (real hosts, real cluster)

![Why are my pods restarting - real kind cluster](screenshots/02-live-ai-model/c27-dvsynq-kube-why-are-my-pods-restarting-on-a-real-kind-cluster-live-answer-checks.jpg)

![Find certificates expiring in 30 days](screenshots/02-live-ai-model/c28-cli-dvsynq-ask-find-certificates-expiring-in-30-days-live-model-real-host-live-a.jpg)

![Compare configuration across all four sites](screenshots/02-live-ai-model/c30-cli-dvsynq-ask-compare-configuration-across-all-four-sites-live-model-4-site-acc.jpg)

---

## 11. DVSynq Insight - AI root cause analysis

Tools -> **Insight** offers ready-made investigations; each hands a precise question to DVSynq Brain, which investigates with read-only commands first,
cites evidence and proposes literal fixes (changes still need your approval):

- Analyze the active screen
- Why are my pods restarting?
- Root cause of Pulse warnings
- Tunnel doctor
- Certificates expiring in 30 days
- Trace an ID across tabs (merged timeline from several hosts' logs or a namespace)

![Insight dialog](screenshots/01-dvsynq-brand-modules-cli/s19b-dvsynq-insight-root-cause-workflows-dialog.jpg)

![Insight hands the question to Brain](screenshots/01-dvsynq-brand-modules-cli/s19-dvsynq-insight-root-cause-workflows-brain.jpg)

---

## 12. DVSynq Memory - knowledge base (RAG) and command history

### Knowledge (RAG)
**Memory -> Knowledge**: upload runbooks, MOPs and screenshots (↥) or drop them into `%APPDATA%\DVSynq\kb` - new and changed files are picked up automatically.
Supported: PDF (scanned ones are OCR'd locally), DOCX, XLSX, PPTX, Markdown, images (PNG/JPG/GIF/BMP/WEBP/TIFF - local OCR) and any Notepad++ text file
in any encoding and with any extension. Search shows passages with a citation `document:line (page/sheet/slide)`; click to open the document at that line.
Brain answers from your runbooks with the same citations and says so when the answer is not in them.

![Knowledge base panel](screenshots/06-memory-knowledge-base/s01-knowledge-base-panel.jpg)

![Upload runbooks in 6 formats](screenshots/06-memory-knowledge-base/s02a-upload-real-runbooks-in-6-formats-a-scanned-pdf-kb-documents.jpg)

![Citation viewer](screenshots/06-memory-knowledge-base/s04a-citations-open-the-document-at-the-cited-line-original-file-citation-viewer.jpg)

![Brain answers from your runbook with a citation](screenshots/06-memory-knowledge-base/s07a-agent-rag-answer-with-citation-openrouter-openai-protocol-agent-rag-answer.jpg)

![Question not covered by the KB](screenshots/06-memory-knowledge-base/s09-agent-rag-question-not-covered-by-the-kb.jpg)

### Command history (`dvsynq.db`)
**Memory -> Command history** lists every command DVSynq ran or sent for you, with source (*cmdbar, flow, agent, kube, transfer, cli*), session, host
and exit code. Search, filter by source, show each command once (*unique*), click to put it in the command bar, ▶ to run it on the active tab, 📋 to copy.
Brain can search it too ("what did I run on DELTA9 last time?"), and so can `dvsynq history`.

![Command history](screenshots/01-dvsynq-brand-modules-cli/s17-dvsynq-memory-command-history-in-dvsynq-db-command-bar-flow-kube-transfer.jpg)

---

## 13. DVSynq Flow - snippets, macros, scripts

- **Snippets:** saved commands by folder; click to run on the active tab, Shift+click for the ticked tabs, ★ to pin to the button bar.
  Placeholders build commands from choices: `kubectl --context {{context:alpha9-11-k8s2-oidc|alpha9-11-k8s1-oidc|charlie9-11-k8s1-oidc}} -n {{namespace}} logs {{pod}}`.
- **Macros:** tab menu -> record, then replay on any tab.
- **Python scripts** (SecureCRT style): the `dt` API opens sessions, sends text, waits for prompts, runs commands and reads output.
- **MultiExec** toggle.

![Flow panel](screenshots/01-dvsynq-brand-modules-cli/s18-dvsynq-flow-snippets-macros-multiexec-and-scripts-in-one-panel.jpg)

![Command builder with placeholder choices](screenshots/03-terminal-sessions-workspace/s15-command-builder-snippet-with-placeholder-choices.jpg)

![Button bar snippet](screenshots/03-terminal-sessions-workspace/s14-button-bar-snippet.jpg)

![Macro record and replay](screenshots/03-terminal-sessions-workspace/s17-macro-record-replay.jpg)

![Python script with the dt API](screenshots/03-terminal-sessions-workspace/s28-securecrt-style-python-script-dt-api.jpg)

---

## 14. DVSynq Vault - credentials

Tools -> **DVSynq Vault**: an identity holds a username plus a password or key file. Point many sessions at one identity and change the password once.
Secrets are encrypted with Windows DPAPI for your Windows user and are never written to `dvsynq.yaml`, logs or reports.

![Credential vault identity](screenshots/03-terminal-sessions-workspace/s06-credential-vault-identity-shared-by-sessions.jpg)

![Connect using the vault identity](screenshots/03-terminal-sessions-workspace/s09-connect-using-the-vault-identity.jpg)

---

## 15. Documents and MOPs

Ask Brain to *"create a MOP of what we did"*, or Tools -> **New MOP**. Exports: **TXT** (Notepad++ friendly - UTF-8 with BOM, CRLF, ASCII rules, every command
on its own line), PDF, HTML, Markdown, `.sh` and `.ps1`. Commands are always literal. Reports (health checks, sweeps) are saved as filterable HTML.
All carry the DVSynq AI footer.

![MOP generator and Documents panel](screenshots/03-terminal-sessions-workspace/s31-mop-generator-txt-pdf-html-md-documents-panel.jpg)

![MOP .txt opens cleanly in Notepad++](screenshots/07-notepadpp-files-and-ocr/s12-mop-txt-export-opens-cleanly-in-notepad-utf-8-bom-cr-lf.jpg)

![Documents and MOPs created by the model](screenshots/02-live-ai-model/ui7-documents-and-mops-created-by-the-model.jpg)

---

## 16. Workspace - docking, layouts, focus, reset

Every panel can be resized, docked left/right/bottom, stacked as tabs, split into panes or floated as a window. Drag a panel's tab to move it, or use its ⋮ menu.
**View ▾** shows or hides panels and docks. **⛶ Focus** (**Ctrl+Shift+Z**) hides all panels. **⟲ Reset view** (**Ctrl+Shift+0**) restores the default.
The layout is saved and restored across restarts. **Layouts** saves sets of open tabs.

![Resize docks with splitters](screenshots/03-terminal-sessions-workspace/s46-workspace-resize-docks-with-splitters.jpg)

![Drag panels between docks](screenshots/03-terminal-sessions-workspace/s47-workspace-drag-panels-to-dock-bottom-onto-another-group.jpg)

![Float a panel](screenshots/03-terminal-sessions-workspace/s49-workspace-float-a-panel-as-a-movable-resizable-window.jpg)

![Focus mode and reset view](screenshots/03-terminal-sessions-workspace/s51-workspace-focus-mode-reset-view-ctrl-shift-0.jpg)

![Session layouts](screenshots/03-terminal-sessions-workspace/s29-layouts-save-close-all-restore.jpg)

**Command palette** (**Ctrl+Shift+P**) finds any action, session, snippet or theme by name.

![Command palette](screenshots/03-terminal-sessions-workspace/s33-command-palette-ctrl-shift-p.jpg)

---

## 17. Themes and settings

Toolbar **◐** or Settings -> General. **12 app themes**, each with a matching terminal (CLI) scheme. Every one is checked by the tests: the
terminal really renders its background, text has at least 4.5:1 contrast and every ANSI colour at least 3:1, and the screenshot shows real coloured CLI output.

| Theme | Look | Terminal (CLI) background |
|---|---|---|
| **DVSynq** (default) | Midnight Black, Electric Cyan, Neon Violet | `#07090D` |
| **Windows light** | White background with **Windows system colours** (Canvas, CanvasText, Highlight - follows your Windows accent) | **white** `#FFFFFF`, Windows-console colours darkened for white |
| **System** | Follows Windows light/dark mode live | white in light mode, `#0C0C0C` in dark mode |
| Windows dark | Windows 11 dark | `#0C0C0C` (Campbell) |
| GitHub light | Light grey UI | near-white `#FAFAFA` (One Half Light) |
| Midnight | Deep blue-black | `#0B0E14` |
| Solarized light / dark | Solarized | `#FDF6E3` / `#002B36` |
| Dracula | Dracula | `#282A36` |
| Nord | Nord | `#2E3440` |
| High contrast | Black, yellow and cyan | `#000000` |
| Matrix | Green on black | `#000800` |

Terminal colours follow the app theme (*Match app theme*), or pick any scheme separately (White, One Half Light, Campbell, PuTTY classic, ...).
**Windows High Contrast** mode always wins: the whole UI switches to your system colours and the CLI to a matching high-contrast scheme.

![DVSynq brand theme](screenshots/03-terminal-sessions-workspace/s52-theme-gallery-dvsynq.jpg)

![Windows light - white CLI, system colours](screenshots/03-terminal-sessions-workspace/s53-theme-gallery-windows-light.jpg)

![System theme following Windows dark mode](screenshots/03-terminal-sessions-workspace/s64a-system-theme-follows-windows-light-dark-mode-live-white-cli-in-light-mode-system.jpg)

![GitHub light - readable bright colours on near-white](screenshots/03-terminal-sessions-workspace/s56-theme-gallery-light.jpg)

![Solarized light](screenshots/03-terminal-sessions-workspace/s58-theme-gallery-solarized-light.jpg)

![Dracula](screenshots/03-terminal-sessions-workspace/s60-theme-gallery-dracula.jpg)

![High contrast](screenshots/03-terminal-sessions-workspace/s62-theme-gallery-high-contrast.jpg)

![Matrix](screenshots/03-terminal-sessions-workspace/s63-theme-gallery-matrix.jpg)

![Windows High Contrast - system colours](screenshots/03-terminal-sessions-workspace/s65a-windows-high-contrast-mode-app-follows-the-system-colours-forced-colours.jpg)

![Theme swatches in Settings](screenshots/03-terminal-sessions-workspace/s34-settings-theme-swatches-app-terminal-colours.jpg)

Settings also cover fonts, scrollback, copy-on-select, right-click paste, highlight rules, logging, keep-alive, tab colours, PuTTY/WinSCP paths and the AI provider.

---

## 18. The `dvsynq` command line

The installer adds `dvsynq` to PATH (it is `dvsynq.cmd` next to `DVSynq.exe`). Output can be piped and redirected. Session names match the
session name or `Folder/Name`, case-insensitively; saved passwords, keys and Vault identities are used, otherwise you are asked (never echoed).

| Command | What it does |
|---|---|
| `dvsynq` | Opens the DVSynq window and returns the prompt. |
| `dvsynq connect ALPHA9` | Opens ALPHA9 in the running window (or starts DVSynq with it). |
| `dvsynq sessions` / `dvsynq sessions --json` | Lists saved sessions by folder. |
| `dvsynq kube ALPHA9 -n alpha9-prod-app-1131` | Health sweep; exit code 1 if pods are not running. |
| `dvsynq kube ALPHA9 previous -n alpha9-prod-app-1131 --pod app-fm-fileserver6-7d9f5` | Previous container logs. Other actions: `nodes pods notrunning restarts events top deploy svc pvc logs describe contexts`; `--context alpha9-11-k8s1-oidc`. |
| `dvsynq monitor ALPHA9 BRAVO9 CHARLIE9 DELTA9 --watch 30` | Pulse table (exit 0 ok / 1 warn / 2 crit without `--watch`). |
| `dvsynq sftp ALPHA9 ls /var/log` | Directory listing (falls back to SCP when there is no SFTP). |
| `dvsynq sftp ALPHA9 get /var/log/messages C:\Temp\messages` | Download. |
| `dvsynq sftp ALPHA9 put C:\Temp\fix.yaml /home/opsuser/fix.yaml` | Upload. `dvsynq scp ...` forces SCP. |
| `dvsynq ai --session ALPHA9` | Interactive DVSynq Brain chat in the console (`/reset`, `/exit`). |
| `dvsynq ask "Why are my Kubernetes pods restarting?" --session ALPHA9` | One question; tool steps and approvals in the console. |
| `dvsynq ask "Find certificates expiring in 30 days" --session ALPHA9` | |
| `dvsynq ask "Analyse these logs and identify the root cause" --attach C:\Temp\fileserver6.log` | |
| `dvsynq ask "Compare configuration across all four sites" -s ALPHA9 -s BRAVO9 -s CHARLIE9 -s DELTA9` | |
| `dvsynq ask "Generate a health check report" --session ALPHA9` | Saves an HTML report in Documents. |
| `dvsynq history kubectl --unique` | Command history; `--source agent`, `--json`. |
| `dvsynq config` / `dvsynq config --path` | Shows `dvsynq.yaml` / its path. |
| `dvsynq version` | `DVSynq AI 1.0.0`. |

**Approvals in the console:** a change prints the command, its impact and asks `approve? [y/N]`. `--yes` applies only to eligible non-terminal steps. Shell commands always require approval. Without a console (piped input) changes are rejected. `--mode readonly|ask|auto` overrides the mode for one run.

![dvsynq sessions / version / help](screenshots/01-dvsynq-brand-modules-cli/s29-cli-dvsynq-sessions-version-help-console-output.jpg)

![dvsynq connect - tab opens in the running window](screenshots/01-dvsynq-brand-modules-cli/s30-cli-dvsynq-connect-alpha9-style-tab-opens-in-the-running-window-console-output.jpg)

![dvsynq monitor](screenshots/01-dvsynq-brand-modules-cli/s31-cli-dvsynq-monitor-dvsynq-pulse-in-the-console-console-output.jpg)

![dvsynq sftp / scp](screenshots/01-dvsynq-brand-modules-cli/s32-cli-dvsynq-sftp-scp-put-get-sha-256-and-scp-fallback-console-output.jpg)

![dvsynq kube on a real cluster](screenshots/01-dvsynq-brand-modules-cli/s33-cli-dvsynq-kube-health-sweep-previous-logs-real-kind-cluster-console-output.jpg)

![dvsynq ask / ai](screenshots/01-dvsynq-brand-modules-cli/s34-cli-dvsynq-ask-ai-dvsynq-brain-in-the-console-tools-on-the-real-host-console-out.jpg)

![dvsynq history / config](screenshots/01-dvsynq-brand-modules-cli/s35-cli-dvsynq-history-dvsynq-config-console-output.jpg)

![Live model: dvsynq ask "Why are my Kubernetes pods restarting?"](screenshots/02-live-ai-model/c29-cli-dvsynq-ask-why-are-my-kubernetes-pods-restarting-live-model-kind-cluster-liv.jpg)

![Live model: dvsynq ask "Generate a health check report"](screenshots/02-live-ai-model/c31-cli-dvsynq-ask-generate-a-health-check-report-live-model-real-host-live-answer-c.jpg)

![Live model: dvsynq ask "Analyse these logs" --attach](screenshots/02-live-ai-model/c32-cli-dvsynq-ask-analyse-these-logs-and-identify-the-root-cause-attach-live-model.jpg)

---

## 19. Configuration files and data folder

Everything lives in `%APPDATA%\DVSynq` (Tools -> *Data folder*; `dvsynq config --path`). Override with the `DVSYNQ_HOME` environment variable
or `DVSynq.exe --data-dir D:\DVSynqData`.

| File / folder | Contents |
|---|---|
| `dvsynq.yaml` | All settings, human-editable (edit while DVSynq is closed). A broken file is set aside as `dvsynq.yaml.corrupt-<time>` and DVSynq starts with defaults and a warning. No secrets. |
| `dvsynq.db` | SQLite command history (DVSynq Memory). |
| `secrets.json` | Passwords and API keys, encrypted with Windows DPAPI. |
| `sessions.json`, `identities.json`, `tunnels.json`, `snippets.json`, `macros.json`, `layouts.json` | Sessions, vault, tunnels, Flow and layouts. |
| `kb\` | Your knowledge-base documents (drop files here). |
| `documents\` | MOPs and reports. |
| `logs\` | Session logs. |
| `agent\` | Brain conversations. |

![dvsynq.yaml and dvsynq.db](screenshots/01-dvsynq-brand-modules-cli/s07-configuration-dvsynq-yaml-local-database-dvsynq-db-evidence-card.jpg)

---

## 20. Keyboard shortcuts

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

### Additional shortcuts


| Shortcut | Action |
|---|---|
| Ctrl+Shift+P | Command palette |
| Ctrl+Shift+T | Quick connect |
| Ctrl+Shift+N | New session |
| Ctrl+Shift+D | Duplicate tab |
| Ctrl+Shift+W | Close tab |
| Ctrl+Tab / Ctrl+Shift+Tab | Next / previous tab |
| Ctrl+Shift+G | Grid view on/off |
| Ctrl+Shift+B | Multi-tab command mode |
| Alt+1 … Alt+9 | Jump to tab 1-9 |
| Ctrl+Shift+M | MultiExec |
| Ctrl+Shift+F | Find in scrollback |
| Ctrl+Shift+H | Find in all tabs |
| Ctrl+F2 / F2 | Toggle bookmark / next bookmark |
| Ctrl+Shift+L | Filter lines |
| Ctrl+Shift+K | Compare tabs |
| Ctrl+Shift+Y | Text workbench |
| Ctrl+Shift+E | Explain selection with AI |
| Ctrl+Shift+I | Import sessions / restore configuration |
| Ctrl+Shift+X | Export configuration (backup) |
| Alt+F, E, V, S, T, A, W, H | Open the File, Edit, View, Session, Tools, AI, Window, Help menu |
| Ctrl+F1 | Show / minimise the quick-access toolbar |
| F1 | User guide |
| Ctrl+Shift+A | Brain panel |
| Ctrl+Shift+S | Transfer panel |
| F5 (in a Transfer pane) | Upload / download the selection |
| Ctrl+Shift+Z | Focus terminals |
| Ctrl+Shift+0 | Reset view |
| Ctrl+Shift+C / Ctrl+Shift+V | Copy / paste in the terminal |
| Ctrl + / Ctrl - | Font size |
| Ctrl+S | Save in the remote editor |
| Enter / Shift+Enter | Send / new line in Brain |

---

## 21. Troubleshooting

| Symptom | What to do |
|---|---|
| "native window unavailable" | Install the Microsoft Edge WebView2 Runtime, or start with `DVSynq.exe --browser`. |
| AI says "no API key" | Settings -> AI -> paste the key or *Sign in with OpenRouter*; or set `OPENROUTER_API_KEY`. Local Ollama/LM Studio need no key. |
| AI model "no longer available" | Nothing to do: with model *auto* DVSynq switches to a live model and tells you which. |
| `kubectl` asks for an OIDC login | Brain shows the device-login URL and code as a toast; finish the login in your browser and ask again. |
| Transfer says SFTP is not available | Use *Auto* or *SCP* - DVSynq falls back to SCP for hosts without the SFTP subsystem. |
| Tunnel will not start | Tunnels -> 🩺 Tunnel Doctor (port in use, `AllowTcpForwarding no`, unreachable destination...). |
| A panel disappeared | View ▾ -> tick the panel, or ⟲ Reset view (Ctrl+Shift+0). |
| `dvsynq` not found in cmd | Re-run the installer with *Add the dvsynq command to PATH*, then open a new terminal. |
| Check the install | `DVSynq.exe --smoke` (exit code 0 = OK) or `DVSynq.exe --selftest`. |

Built-in help: Memory -> Knowledge contains this product's user guide, troubleshooting, tunnels and PROD quick reference, so Brain can answer "how do I..." questions offline.

---

## 22. How DVSynq is tested

Every release is built and tested by GitHub Actions:

- **Windows:** unit tests, a PyInstaller build, `DVSynq.exe --smoke`, a CLI smoke test through `dvsynq.cmd` with piped output, and the installer.
- **Linux runner, real systems:** three real OpenSSH servers (normal; `AllowTcpForwarding no`; no SFTP subsystem), four site accounts with different configs, and a real Kubernetes (kind) cluster with a healthy deployment and a crash-looping pod.
- **UI sweeps in a real browser** (158 steps in 1.1.0): brand + modules + multi-tab + CLI + WinSCP-style Transfer 42, full UI 65 (12 themes with rendered-colour checks), AI helpers 16, import + tunnels 10, RAG 12, Notepad++ + OCR 13.
- **Live AI model** (33 cases in 1.0.0): real OpenRouter calls, with every answer checked against ground truth from the hosts and the cluster.
- The API key lives only in an encrypted GitHub secret; reports are scrubbed and the build fails if a key ever appears in a report.

Each release carries `DVSynq-E2E-report.zip` with every result and screenshot. The screenshots in this guide and the [gallery](SCREENSHOTS.md) come from that run.

---

<p align="center"><b>DVSynq AI</b> · Think. Connect. Command. · by <a href="https://www.linkedin.com/in/dheeraj-vishwakarma-61350918">Dheeraj Vishwakarma</a></p>
