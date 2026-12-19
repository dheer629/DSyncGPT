# DVSynq AI · Windows user guide

**Version 1.1.28** · [Download PDF](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.28/DVSynq-User-Guide-1.1.28.pdf) · [Offline ZIP](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.28/DVSynq-User-Guide-1.1.28.zip) · [Release](https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.28) · [Repository](https://github.com/dheer629/DSyncGPT)

Start with [your first five minutes](#your-first-five-minutes), [select terminal tabs](#identify-and-select-targets), [review AI commands](#review-every-ai-shell-command) or [find and replace text](#5-find-and-replace-text).

## Contents

- [1. Install and upgrade](#1-install-and-upgrade)
- [2. Navigate the window](#2-navigate-the-window)
- [3. Connect and import sessions](#3-connect-and-import-sessions)
- [4. Work with terminal tabs](#4-work-with-terminal-tabs)
- [5. Find and replace text](#5-find-and-replace-text)
- [6. Transfer files](#6-transfer-files)
- [7. SSH tunnels and Tunnel Doctor](#7-ssh-tunnels-and-tunnel-doctor)
- [8. Kubernetes health checks](#8-kubernetes-health-checks)
- [9. Monitor hosts with Pulse](#9-monitor-hosts-with-pulse)
- [10. Set up DVSynq Brain](#10-set-up-dvsynq-brain)
- [11. Diagnose with Insight](#11-diagnose-with-insight)
- [12. Search local knowledge](#12-search-local-knowledge)
- [13. Automate with Flow](#13-automate-with-flow)
- [14. Manage credentials in Vault](#14-manage-credentials-in-vault)
- [15. Write a method of procedure](#15-write-a-method-of-procedure)
- [16. Arrange your workspace](#16-arrange-your-workspace)
- [17. Themes and accessibility](#17-themes-and-accessibility)
- [18. Command-line reference](#18-command-line-reference)
- [19. Configuration and storage](#19-configuration-and-storage)
- [20. Windows keyboard shortcuts](#20-windows-keyboard-shortcuts)
- [21. Troubleshooting](#21-troubleshooting)
- [22. Release verification](#22-release-verification)

## 1. Install and upgrade

**Windows x64** · Save your work and close DheerTerm and DVSynq first. Setup can stop running copies. Download the package and SHA256SUMS.txt from the same release. Compare the full hash before launching.

| You have | Do this |
|---|---|
| `DVSynq-Setup-1.1.28.exe` (recommended) | Run it. No admin rights needed · it installs to `%LOCALAPPDATA%\Programs\DVSynq`, adds Start-menu and desktop shortcuts, and (tick **Add the dvsynq command to PATH**) installs the `dvsynq` command line. |
| `DVSynq-Windows-1.1.28.zip` (portable) | Unzip it and double-click `DVSynq\DVSynq.exe`. Nothing is installed. |
| `DVSynq-BuildKit-1.1.28.zip` (source + bundled Python) | Unzip it. `Build_EXE.bat` builds the app folder `dist\DVSynq\` (tests included) and `Run_DVSynq.bat` runs it. No Python install, venv, pip or internet is needed. |
| The app does not open | Start menu → **DVSynq AI (debug start - shows errors)**, or run `DVSynq_Debug.bat`. It shows every message and the start-up log. |

Download from the [latest release](https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.28) and compare with `SHA256SUMS.txt`:

```powershell
Get-FileHash .\DVSynq-Setup-1.1.28.exe -Algorithm SHA256
```

**Check an install:** Start menu → *DVSynq AI self test*, or `DVSynq.exe --smoke` (exit code 0 = all checks pass).

**Upgrading from DheerTerm.** The installer replaces DheerTerm (same product id) and removes its old shortcuts. On first start DVSynq copies
`%APPDATA%\DheerTerm` to `%APPDATA%\DVSynq` - sessions, folders, vault identities, saved passwords, tunnels, snippets, macros, knowledge base,
conversations, logs and settings. The DheerTerm folder is left untouched, so you can roll back. A `MIGRATED_FROM.txt` file records the copy.
The old default theme switches to the DVSynq brand theme · every other setting is kept.

**First start - the home screen** shows the logo, tagline, one chip per module (click a chip to open it) and the developer's LinkedIn button.

![The start screen before the first connection.](images/1.1.23/brand.jpg)

*The start screen before the first connection.*

[Back to contents](#contents)

### Your first five minutes

1. Open DVSynq. Press **Ctrl+T**, enter `local://` and connect. You can use the terminal without configuring an AI provider.
2. In a Windows PowerShell tab, run the example below. If you use another shell, start PowerShell first with `powershell.exe`.
3. Select **Ctrl+F**, search for `worker`, then press **Esc**. Press **Ctrl+H** to edit a copy. Replace `pending` with `under review` and save the copy. The original line remains in scrollback.
4. Use **Ctrl+N** to save an SSH session named **ALPHA9** for an authorized lab host. Verify its host key fingerprint through a trusted channel before accepting a new key. Use **Ctrl+Tab** to return to your local shell.

```powershell
hostname
'service=api status=ready'
'service=worker status=pending'
'service=queue status=ready'
```

**Example names** · Substitute your own sessions, paths, context and namespace throughout. Linux commands assume a compatible remote shell. Search the keyboard guide with **Ctrl+/**.

![A connected session with the command bar below the terminal.](images/1.1.23/connect.jpg)

*A connected session with the command bar below the terminal.*

[Back to contents](#contents)

## 2. Navigate the window

DVSynq opens in a **minimal look, like SuperPuTTY**: a menu bar, quick connect, the sessions tree and your terminals. Everything else is in the menus.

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

The developer's name and LinkedIn are under **Help → About**.

![Search actions, sessions and themes from the command palette.](images/1.1.23/palette.jpg)

*Search actions, sessions and themes from the command palette.*

[Back to contents](#contents)

### Choose the right panel

**About DVSynq** (click the logo) shows the product ecosystem - click a row to open that module - and the identity of your install
(executable, CLI, `dvsynq.yaml` path, `dvsynq.db` with its command count, brand colours).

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

![The session tree, active terminal and Brain panel share one window.](images/1.1.23/home.jpg)

*The session tree, active terminal and Brain panel share one window.*

[Back to contents](#contents)

## 3. Connect and import sessions

**New session:** `+` in the Connect panel or **Ctrl+Shift+N**. Use `/` in *Folder* for nesting, e.g. `PROD/ALPHA`.

- **General:** name, folder, protocol (SSH, Telnet, Raw, Serial, local shell, RDP, VNC), host, port, username, colour, notes.
- **Credentials:** auth (auto / password / key / agent-Pageant), key file (OpenSSH/PEM · convert `.ppk` with PuTTYgen), *save password* (encrypted with Windows DPAPI), vault identity, jump host (another saved SSH session).
- **Advanced:** logon actions (SecureCRT-style expect/send pairs), startup commands (one per line), SSH tunnels started with the session, X11 forwarding, agent forwarding, auto-reconnect, keep-alive, session logging, keyword highlighting, terminal type, encoding, environment.

Double-click a session to connect · logon actions and startup commands run, and the tab turns green.

Right-click a session for: Connect, Edit, Duplicate, Delete, Move to folder, Open in PuTTY/WinSCP, Copy as ssh command.

### Quick connect
Type `user@host:port` in the toolbar box (**Ctrl+Shift+T**) and press Enter. Other protocols: `telnet://host:23`, `raw://host:7000`,
`serial://COM3@115200`, `local://`. Tick **save** to keep it as a session. Without a saved password you are prompted (never echoed).

### Import
Tools → **Import / restore**. Sources:

- PuTTY saved sessions (Windows registry) or a PuTTY `.reg` export - including port forwards, X11, agent forwarding, proxy, serial settings.
- SuperPuTTY `Sessions.XML` (folders kept · sessions that load a PuTTY saved session inherit its tunnels and key · `ExtraArgs` `-L/-R/-D` are converted).
- MobaXterm `.mxtsessions` / `MobaXterm.ini`, SecureCRT Sessions folder or a zip of it, OpenSSH `~/.ssh/config` (with `LocalForward`/`RemoteForward`/`DynamicForward`).

> **Try it**
> Save two lab hosts in the same folder. Open each and run `hostname` to verify the tab labels. Use SSH for sensitive work. Telnet traffic is unencrypted.

![Create a named session and choose its connection settings.](images/1.1.23/session.jpg)

*Create a named session and choose its connection settings.*

[Back to contents](#contents)

### Back up settings


Tools → **Export config** saves one file, `DVSynq-config-<date>-<time>.json`, to your **Downloads** folder.
The dialog then shows its path and has an **Open folder** button.

| Part | What is in it |
|---|---|
| Sessions and folders | every session with its folder, tunnels, jump host, colour and options · empty folders too |
| Credential vault | identities (user, auth, key file) · sessions keep pointing at them |
| Tunnels | saved tunnels, still linked to their session |
| Snippets | snippets, including the pinned hot buttons |
| Recorded macros, saved layouts | as saved |
| Settings | everything from `dvsynq.yaml`: theme, fonts, tab colours, AI provider/model, mode, ... |

- **Passwords and API keys are never written in plain text.** They are left out unless you tick *Include saved passwords and API keys*.
  They are then encrypted with your passphrase (PBKDF2-SHA256, 600,000 rounds, plus Fernet/AES), so the file is safe to keep or mail.
- The dialog also has *sessions only (JSON)* and *OpenSSH config* exports.

> **Try it**
> Export a sessions-only file for a teammate. Inspect it for internal hostnames, usernames and logon actions before sharing.

![Export options let you control which settings travel with the backup.](images/1.1.23/export.jpg)

*Export options let you control which settings travel with the backup.*

[Back to contents](#contents)

### Restore on another PC

Tools → **Import / restore** → *DVSynq configuration*: pick the file. A summary of what it holds is shown before anything changes.

- **Merge** keeps your own sessions. Sessions with the same folder and name are updated, not duplicated, and running the import again changes nothing.
- **Replace** makes the configuration exactly the file's.
- If the file has encrypted passwords, type its passphrase. A wrong passphrase imports nothing, or you can choose to import without the passwords.
- Your current configuration is always saved first to `%APPDATA%\DVSynq\backups\dvsynq-config-<time>-before-import.json`.
  To undo an import, import that file with **Replace**.

From the command line:

```
dvsynq config --export D:\backup\dvsynq-config.json --passphrase "my pass phrase"
dvsynq config --import D:\backup\dvsynq-config.json --passphrase "my pass phrase"
dvsynq config --import D:\backup\dvsynq-config.json --replace
dvsynq config --import D:\backup\dvsynq-config.json --skip-secrets
```

> **Try it**
> Start with Merge and skip secrets. Open one restored connection and confirm the folder, username, key path and proxy. Keep a separate protected backup before using Replace.

![Choose the import mode and review the affected sessions.](images/1.1.23/restore.jpg)

*Choose the import mode and review the affected sessions.*

[Back to contents](#contents)

### Configure a connection


Double-click a session, or use quick connect, and the terminal opens straight away. If the session has no user name, the terminal asks **`login as:`**.
If the server wants a password, it asks **`user@host's password:`** · type it and press Enter. Nothing is echoed. A wrong password prints "Access denied" and asks again, up to 3 tries.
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

![Session settings for port forwarding and connection options.](images/1.1.23/tunnels.jpg)

*Session settings for port forwarding and connection options.*

[Back to contents](#contents)

## 4. Work with terminal tabs

- **Views:** tabs, grid (**Ctrl+Shift+G**), split vertical, split horizontal.

- **Command bar** (bottom): type a command and press Enter to send it to the *active*, *selected* (ticked) or *all* tabs. Up/Down recall history.
  Start with `#` to have DVSynq Brain write the command for you (it is placed in the bar, never run automatically).

- **MultiExec** (**Ctrl+Shift+M**): keystrokes are mirrored into every ticked tab (MobaXterm style).

- **Keyword highlighting:** errors red, warnings yellow, success green, IPs cyan (rules editable in Settings).

- **Find in scrollback** (**Ctrl+F**), copy (**Ctrl+Shift+C**), paste (**Ctrl+Shift+V**), font size (**Ctrl+plus / Ctrl+minus**), next/previous tab (**Ctrl+Tab / Ctrl+Shift+Tab**).

- **Session logging** to `%APPDATA%\DVSynq\logs` with timestamps · Tools → *Session logs* opens the viewer (with "analyse with AI").

- **Tab menu:** duplicate (**Ctrl+Shift+D**), reconnect, rename, colour, start/stop log, record macro, save as session, close (**Ctrl+Shift+W**).

> **Try it**
> Open two test sessions, toggle grid view and switch with Ctrl+Tab. Leave MultiExec off when entering a password or working at an interactive prompt.

![Grid view keeps multiple shells visible at once.](images/1.1.23/grid.jpg)

*Grid view keeps multiple shells visible at once.*

[Back to contents](#contents)

### Identify and select targets


Every tab gets its **own colour**: the tab itself, a coloured frame around its terminal, the pane header in grid and split views,
the chip in the status bar, its chip in the multi-tab bar and its card in Multi-run. The 8 most distinct hues are used first, and no two
open tabs share a colour while a free one exists, so ALPHA9, BRAVO9, CHARLIE9 and DELTA9 never look alike. Tab numbers are shown and **Alt+1 … Alt+9** jumps to them.

- Tab menu (right-click a tab) → **Colour…**: 16 swatches, a custom colour, **Auto** (the next free colour) or no colour.
- Settings → General → **Tab colours**: *Every tab its own colour* (default), *One colour per site folder* (all `PROD/ALPHA` tabs alike), or *Off*.
- A colour set on a saved session (session editor → Tab color) always wins.

Press **Ctrl+Shift+B** and choose **None**. Select only the chips you need. Confirm the target count and hostnames. **Alt+click** a chip to inspect its terminal. A focused tab and a selected broadcast target are separate states.

![The selected tab group and the command target controls.](images/1.1.23/group.jpg)

*The selected tab group and the command target controls.*

[Back to contents](#contents)

### Send or collect a command


Press **Ctrl+Shift+B** (or **Multi-tab** at the left of the command bar). A bar opens above the command bar:

| Control | What it does |
|---|---|
| Coloured chips | One per tab · click to include or exclude it (Alt+click jumps to the tab). Ticking a tab's checkbox does the same. |
| **Site folder…** | Selects every open tab of a folder: `PROD` (all sites), `PROD/ALPHA`, ... |
| **All / None / Invert** | Quick selection (only connected tabs count). |
| **Type** | Enter **types** the command into every selected terminal, as if you typed it in each one (interactive tools, menus, sudo prompts). |
| **Collect** | Enter **runs** the command on every selected tab in parallel on the SSH exec channel (nothing is typed into the terminals) and shows the results side by side in the **Multi-run** panel. |

The colour stripes at the right of the command bar show exactly where Enter will go.

**Multi-run panel:** one card per tab in the tab's colour, with exit code and time. Lines that differ from the first tab are highlighted, so for
the same file on four sites the differences stand out. *Differences only* hides identical lines. **Copy** and **Save** export all results.
**Compare with Brain** asks DVSynq Brain to explain the differences and say which site looks wrong. Double-click a card to open that tab.

**Safety:** a dangerous command (service restarts, deletes, reboots, ...) sent to several tabs always shows a confirmation with its impact and
the exact target tabs. Cancel and nothing runs anywhere.

> **Try it**
> Select two lab SSH tabs. Choose Collect and run `hostname`. Check for two separate results. Switch to Type and run `pwd` in the live shells. Return the target to the active tab afterwards.

![Collect shows results in the Multi-run panel.](images/1.1.23/compare.jpg)

*Collect shows results in the Multi-run panel.*

[Back to contents](#contents)

### Compare two sites

**Compare like with like** · Select the intended Linux hosts and run the first example against the same available file. For the second example, use one matching cluster context at a time. Verify the context even when both sites have similar names.

For AI assistance ask *“Compare the roles on ALPHA9 and BRAVO9. Show me each proposed command and identify missing data.”* Review the targets on every approval card. A separate SSH exec channel may have a different directory or environment from the interactive shell.

Example (Collect, four site tabs selected):

```bash
grep -E 'role|file_mediation|tls_min_version' /home/prod/app.conf
kubectl --context alpha9-11-k8s1-oidc -n alpha9-prod-app-1131 get pods --no-headers | grep -vE 'Running|Completed'
```

Every multi-tab send is kept in DVSynq Memory's command history (source *multitab* or *multirun*).

![Separate tabs preserve the shell state on each host.](images/1.1.23/tabs.jpg)

*Separate tabs preserve the shell state on each host.*

[Back to contents](#contents)

### Read and format terminal output

1. Use **− / +**, **Ctrl+minus / Ctrl+plus** or **Ctrl+mouse wheel** over the terminal. For an exact size, type 8–56 pixels and press Enter. **Ctrl+0** restores each configured size while keeping other styling.
2. Select **Sans serif**, Segoe UI, Aptos, Calibri, Arial or a fixed-width font. Use **B**, **I**, **U** and **S** for bold, italic, underline and strikethrough. Missing fonts fall back to an available face.
3. Open **Format** for line spacing, letter spacing (tracking), colour schemes and custom text and background colours. **Auto colours** restores the session palette. Terminal colours from ANSI output stay available. Low-contrast colours may be adjusted for readability.
4. Changes apply to earlier and incoming output, hidden tabs and new tabs. **Save default** remembers these overrides after restart. **Reset** returns to each session’s settings. Choose **Save default** after Reset to clear saved overrides.

![The toolbar applies each change to every terminal, including retained scrollback.](images/1.1.28/format.jpg)

*The toolbar applies each change to every terminal, including retained scrollback.*

[Back to contents](#contents)

### Read a terminal snapshot

**Page view** opens selected text or up to 5,000 recent terminal rows on a document-style page. It starts with a sans-serif reading font if you have no font override. Select a font or change the text size on the page to update your live tabs too.

The live terminal uses a character grid for cursor placement. Choose a fixed-width font for aligned tables, and use Page view for natural paragraph spacing. The snapshot does not stream new output. Close and reopen it to capture later lines.

**Try it** · Open two tabs, run `hostname` in each and scroll up. Select Arial and 16 px. Return to the first tab and check the earlier output. Open Page view and choose **Copy text**. The clipboard receives plain text without formatting codes.

![Page view shows a read-only snapshot with natural character spacing.](images/1.1.28/document.jpg)

*Page view shows a read-only snapshot with natural character spacing.*

[Back to contents](#contents)

## 5. Find and replace text

| Task | Action |
|---|---|
| Find in the active tab | Press **Ctrl+F**. Enter text, choose case or whole words and check the match count. **F3** moves forward and **Shift+F3** moves back. |
| Replace | Press **Ctrl+H**. Enter the search and replacement text. Try **Replace** once before **Replace all**. Save or copy the result. In a file editor you are editing the document itself. |
| Search open sessions | Press **Ctrl+Shift+H**, enter the term and press Enter. Click a result or move with **F4** and **Shift+F4**. |
| Go to a line | Press **Ctrl+G**, enter the line number and confirm. Escape closes Find. |

**Regular expression example** · Enable Regex and find `service=(\w+) status=ready`. Replace with `$1 is healthy`. The first sample row becomes `api is healthy`. The pending worker row stays unchanged. Replacing terminal text cannot change a running service.

![Ctrl+H opens an editable copy of the terminal output.](images/1.1.23/replace.jpg)

*Ctrl+H opens an editable copy of the terminal output.*

[Back to contents](#contents)

### Filter, bookmark and transform

The toolbar above the terminals gives one-click access to the most used actions.

| Tool | Shortcut | What it does |
|---|---|---|
| Find in all tabs | Ctrl+Shift+H | Regex/case/whole-word search across every tab · results in a Notepad++-style **Search results** panel - click a line to jump. |
| Mark all / bookmarks | Ctrl+F2, F2 | Highlight every match · jump between bookmarked lines. |
| Filter lines | Ctrl+Shift+L | grep the output (invert, context lines), copy/save/ask AI. |
| Compare tabs | Ctrl+Shift+K | Side-by-side diff of two tabs (e.g. the same `kubectl` on ALPHA and BRAVO). |
| Text workbench | Ctrl+Shift+Y | Sort, dedupe, JSON/YAML pretty, Base64, JWT, epoch, extract IPs/pods/errors, regex replace · opens and saves Notepad++ files in any encoding/EOL. |
| Regex tester | - | Live matches and groups · save or copy output. |
| Explain selection | Ctrl+Shift+E | DVSynq Brain explains the selected output. |

> **Try it**
> Filter for `pending` in the sample. Include context to see the neighboring services. Copy the result to the workbench and remove duplicate rows.

![Filter lines keeps matching output together for review.](images/1.1.23/filter.jpg)

*Filter lines keeps matching output together for review.*

[Back to contents](#contents)

### Inspect differences

1. Run the same read-only query on two authorized test hosts, for example `uname -sr`. Use comparable output and remove unrelated history from the comparison.
2. Press **Ctrl+Shift+K** and choose the two tabs. Check which host appears on each side before interpreting a difference.
3. Use **Ctrl+Shift+Y** for the text workbench. For a formatting exercise paste `{"service":"api","replicas":2}`, format JSON, and save a new file. Preserve its encoding and line endings if another tool consumes it.

**Other tools** · Use the regex tester to inspect capture groups. Open Tools for network diagnostics or JWT decoding. Decoding a token does not verify its signature. Use synthetic values in examples and keep live tokens out of screenshots.

![A side-by-side comparison highlights differing rows.](images/1.1.23/diff.jpg)

*A side-by-side comparison highlights differing rows.*

[Back to contents](#contents)

## 6. Transfer files

Open **Transfer** (or **Ctrl+Shift+S**). It works like **WinSCP**: **Local** (this PC) on the left and **Remote** (the active SSH tab's host)
on the right, each with its own path bar, Up, Refresh and New folder. **⇔ Wide view** docks Transfer full-width at the bottom · in a narrow
panel the two sides stack.

| Action | How |
|---|---|
| Browse | Double-click a folder · **↑** or Backspace goes up · type a path and press Enter. Local **Places…** has Home, Desktop, Downloads, Documents and every drive. |
| Select | Click · **Ctrl+click** adds an item, **Shift+click** selects a range, **Ctrl+A** selects all. |
| Upload | Drag local files/folders onto Remote, or **Upload →**, or **F5** in the Local pane, or double-click a local file. |
| Download | Drag remote files/folders onto Local, or **← Download**, or **F5** in the Remote pane, or double-click a remote file. |
| Into a sub-folder | Drop onto a folder **row** instead of the empty list. |
| From Windows Explorer | Drop files onto **Remote** to upload them, or onto **Local** to copy them into that folder. |
| Out to Explorer / desktop | Drag a remote file out of the window. |
| Folders | Copied **recursively** in both directions. |
| Existing files | Never overwritten silently: you get a list and an *Overwrite?* question. |
| Rename / delete / chmod / edit | Row buttons on either side (Remote also has the editor, `tail -f` and *Analyze with AI*). |

![Transfer shows local and remote folders alongside the transfer queue.](images/1.1.23/transfer.jpg)

*Transfer shows local and remote folders alongside the transfer queue.*

[Back to contents](#contents)

### Check the queue and protocol

The **transfer queue** under the panes shows each job: direction, files, folders, size, time and protocol.

**Protocol:** the selector at the top has three modes.

| Mode | Behaviour |
|---|---|
| **Auto** (default) | SFTP · if the server has no SFTP subsystem it falls back to SCP automatically and remembers it for that connection. |
| **SFTP** | SFTP only. |
| **SCP** | SCP only (listing via `ls` on the exec channel). |

Everything works in both protocols, including recursive folder copies.

**With DVSynq Brain:** *"download /var/log/app from ALPHA9 to my Downloads"* or *"upload C:\Temp\fix.yaml to /home/opsuser"*. Brain uses
`transfer_files` (approval-gated like any change) and opens Transfer to show the result.

Every transfer is recorded in the command history (source *transfer*). CLI: `dvsynq sftp ALPHA9 get|put ...` (see [the CLI](#18-command-line-reference)).

> **Try it**
> Download a small test log to an empty folder. Wait for completion, check its size and open the copy. Verify a binary transfer with SHA-256 at both ends.

![Browse directories and check the destination before starting a copy.](images/1.1.23/folders.jpg)

*Browse directories and check the destination before starting a copy.*

[Back to contents](#contents)

## 7. SSH tunnels and Tunnel Doctor

**Tunnels** panel → `+`: local (`-L`), remote (`-R`) or dynamic SOCKS5 (`-D`), listen host/port (*Find free port*), destination, via which session,
auto-start. Tunnels in a session start when the session connects.

**Tunnel Doctor** (DVSynq Insight) diagnoses a failing tunnel: local port already in use (and by which process), destination unreachable,
`AllowTcpForwarding no` / `PermitOpen` on the server, firewall, wrong bind address. It proposes fixes with their impact · nothing changes until you click **Apply fix**.

> **Try it**
> For a lab HTTP service listening on the SSH host, create a local forward from port 18080 to `127.0.0.1:8080`. Start it, open `http://127.0.0.1:18080` locally, then stop the tunnel. Keep the listener private.

![Tunnel Doctor reports a forwarding failure and possible causes.](images/1.1.23/doctor.jpg)

*Tunnel Doctor reports a forwarding failure and possible causes.*

[Back to contents](#contents)

## 8. Kubernetes health checks

Open **Kube**. It runs on the **active tab** - any host where `kubectl` works (your director host, a jump host with OIDC kubeconfig, WSL).
Fill **context** (optional) and **namespace** (empty = all namespaces), then click an action. The literal command is shown above the output and
saved to the command history, ready to copy into a runbook.

| Read-only actions (run on the SSH exec channel, nothing is typed into your terminal) |
|---|
| Health sweep · Nodes · Pods · Not running · Restarting · Warnings · Top pods · Deployments · Services · PVCs · Logs · Prev. logs · Describe · Contexts |

The **health sweep** runs nodes, not-running pods, restarts > 3, warning events, top pods, unbound PVCs, failed Helm releases and Flux
objects that are not ready, with a summary line.

Double-click a pod name in the output to select it, then **Prev. logs** shows why the last container crashed. If the container runtime has already
discarded the previous log (common in CrashLoopBackOff), Kube shows the current container's log, which holds the last crash, and says so.

**Changing actions** - *Rollout restart*, *Delete pod*, *Scale* - are only **typed** into the terminal for you to review and press Enter.
DVSynq never runs them silently. Check the context, namespace and resource name before confirming.

> **Try it**
> Check `kubectl config current-context` and `kubectl auth can-i list pods -n prod-demo` on the target. Run the sweep. Treat Forbidden as missing visibility. Record what was skipped.

![Kube runs checks through the active session.](images/1.1.23/kube.jpg)

*Kube runs checks through the active session.*

[Back to contents](#contents)

### Investigate a restarting pod

1. Set the context and namespace. Sort the findings by restart count and identify the affected pod and container.
2. Compare current and previous logs. Use Describe and Events to locate the last termination, exit code and probe failures.
3. Record timestamps, pod name and namespace. If the container has no previous instance, use events and current logs. Keep restart or delete actions separate from evidence collection.

Example commands Kube shows (literal, per site):

```bash
kubectl --context alpha9-11-k8s1-oidc get pods -n alpha9-prod-app-1131 -o wide
kubectl --context alpha9-11-k8s1-oidc -n alpha9-prod-app-1131 logs app-fm-fileserver6-7d9f5 --all-containers --timestamps --previous --tail=300
kubectl --context charlie9-11-k8s1-oidc get events -n charlie9-prod-app-1131 --field-selector type=Warning --sort-by=.lastTimestamp
```

**Ask Brain** sends the result to DVSynq Brain for root cause and literal fixes. CLI: [`dvsynq kube`](#18-command-line-reference).

![Previous container logs help distinguish startup failures from later crashes.](images/1.1.23/logs.jpg)

*Previous container logs help distinguish startup failures from later crashes.*

[Back to contents](#contents)

## 9. Monitor hosts with Pulse

Open **Pulse**. Every open tab is probed **read-only on the SSH exec channel** (nothing appears in your terminal): load per CPU, memory used,
disk use of `/` and `/var`, uptime, failed systemd units, hostname, plus link latency. Tunnels are listed with their state.

| Level | Load per CPU | Memory | Disk |
|---|---|---|---|
| ok | below 1.0 | below 85 % | below 85 % |
| warn | 1.0 or more | 85 % or more | 85 % or more (or any failed unit) |
| crit | 2.0 or more | 95 % or more | 95 % or more |

Pulse refreshes every 30 s while visible (*auto*), or click **Probe now**. Click a card to open that tab. **Insight** asks DVSynq Brain for the root
cause of every host that is not OK.

CLI: `dvsynq monitor ALPHA9 BRAVO9 --watch 30`.

> **Try it**
> Start a 30-second watch over two SSH hosts. Compare warnings with `df -h / /var` on the same host. Press Ctrl+C in the console to end the watch.

![Pulse brings host metrics into one table.](images/1.1.23/pulse.jpg)

*Pulse brings host metrics into one table.*

[Back to contents](#contents)

## 10. Set up DVSynq Brain

1. Open **Settings → AI agent**. Select the provider first. Switching providers clears unsaved key input. For OpenRouter, click **Sign in with OpenRouter** and approve the browser request to save a key.
2. For OpenAI, choose **Continue with ChatGPT** and review the requested plan permissions. Availability depends on account eligibility and consent. Pick an existing registration or add an account. Click **Use account** for a connected registration.
3. For Google and Microsoft, follow the next two pages. For other hosted services choose **Open API key portal**, sign in there and paste a key. Alternatively, switch to OpenRouter if it offers your model. That changes the service handling requests and billing.
4. Click **Browse**, select a model and choose **Test connection**. Check the result and click **Save**. Start a new chat before switching contexts. A test sends a short request that can incur charges.

**Privacy** · Sign-in stores a credential immediately. Browser sessions take priority over saved keys. Sign out to use an API key again. Review attached data and terminal context before sharing them with a model.

![OpenAI offers ChatGPT plan sign-in and a separate API key option.](images/1.1.24/openai.jpg)

*OpenAI offers ChatGPT plan sign-in and a separate API key option.*

[Back to contents](#contents)

### Sign in with Google for Gemini

1. Choose **gemini** and expand **Desktop app registration**. Select **Open registration portal**. Use an authorized Google Cloud project with the Generative Language API enabled.
2. Configure consent and authorized test users as needed. Create an OAuth client of type **Desktop app** and download its JSON. Keep this file private.
3. Select **Load Google Desktop JSON**. Verify the project ID. Click **Sign in with Google**. Review the Cloud Platform permission, which extends beyond Gemini, before granting it. An API key is available as an alternative.
4. Return to DVSynq, select an available model, test and save. If blocked, check project permissions, consent settings and the correct signed-in account.

**Example** · Use a dedicated development project and ask “Explain the difference between a Kubernetes pod and a deployment without using tools.”

![Select Desktop app registration to load a Google OAuth client file.](images/1.1.24/gemini.jpg)

*Select Desktop app registration to load a Google OAuth client file.*

[Back to contents](#contents)

### Sign in with Microsoft for Azure

1. Choose **azure** and expand **Desktop app registration**. Register a public mobile and desktop app in Microsoft Entra. Use the redirect URI `http://localhost/oauth/azure/callback`. DVSynq adds the local port at runtime.
2. Enter the application client ID and, if required, the tenant ID. Your organization must grant the application delegated access and the user appropriate access to the Azure AI resource.
3. In Advanced set `https://RESOURCE.openai.azure.com/openai/v1` using your resource name. Enter the **deployment name** as Model. Choose **Sign in with Microsoft**, finish consent, then test and save.

**Sign out** · Google and Microsoft sign-out removes the session locally. Manage remote consent in your account. ChatGPT sign-out also requests session revocation. Windows protects the local browser session with DPAPI. DVSynq configuration exports exclude browser sessions.

![Microsoft sign-in uses a public desktop client and your Azure resource.](images/1.1.24/azure.jpg)

*Microsoft sign-in uses a public desktop client and your Azure resource.*

[Back to contents](#contents)

### Sign in with EricAI

1. Use the approved EricAI Python environment on your PC. In PowerShell, run `ericai --ericsson-test-connectivity` and `ericai api models.list`. Complete any required client login.
2. If detection fails, set `DVSYNQ_ERICAI_PYTHON` to the absolute path of the trusted Python executable containing EricAI. Restart DVSynq. See the [Windows setup instructions](https://github.com/dheer629/DSyncGPT/blob/v1.1.28/docs/ERICAI.md).
3. Choose **Settings → AI agent → EricAI**. Click **Sign in with EricAI** to request the model list. The installed client manages SSO. If `ERICAI_API_KEY` is set, choose **Check EricAI access**.
4. Pick an authorized chat model, use **Test connection** and **Save**. Start a new conversation and ask *“Explain the main reasons a pod might restart.”*

**Tool calling** · Responses arrive as complete messages. Enable tools only with a compatible model and SDK. Check every proposed shell command before approving. Manage sign-out through the installed client.

![Example model list from the simulated EricAI client. Available models depend on your account.](images/1.1.25/ericai.jpg)

*Example model list from the simulated EricAI client. Available models depend on your account.*

[Back to contents](#contents)

### Open Ericli in Windows CMD

1. Install the approved Ericli client. In Command Prompt, run `where.exe ericli` to check the location.
2. In **Settings → AI agent**, select **Ericli · Open in CMD**. You can also use the Brain shortcut or search the command palette for Ericli.
3. Verify the displayed path. Choose **Open CMD window** to run the launcher once without arguments. Choose **Cancel** to leave it closed.
4. If prompted, select your work account in the Microsoft browser window. After authentication completes, return to CMD. Keep callback URLs private.

**If detection fails** · Set the Windows user environment variable `DVSYNQ_ERICLI_PATH` to the full path of a trusted local .exe, .cmd or .bat file, without quotes or arguments. Restart DVSynq. For example, use `C:/Tools/Ericli/ericli.cmd` if that is the approved launcher.

**Session boundary** · Ericli controls its browser callback and actions. DVSynq command approval, redaction and terminal logging do not apply in the external console. Your Brain provider stays selected. Use EricAI for SDK chat inside Brain.

![Review the path before launch. This example uses a simulated installation.](images/1.1.26/ericli.jpg)

*Review the path before launch. This example uses a simulated installation.*

[Back to contents](#contents)

### Provider and credential reference

| Provider | Credential or setup |
|---|---|
| EricAI | Installed Python client with SSO or `ERICAI_API_KEY` |
| OpenRouter | Browser sign-in or `OPENROUTER_API_KEY` |
| OpenAI | `OPENAI_API_KEY` · Choose a direct model ID from Browse. |
| Anthropic | `ANTHROPIC_API_KEY` |
| Gemini | `GEMINI_API_KEY` |
| Groq | `GROQ_API_KEY` |
| DeepSeek | `DEEPSEEK_API_KEY` |
| Mistral | `MISTRAL_API_KEY` |
| xAI | `XAI_API_KEY` |
| Together | `TOGETHER_API_KEY` |
| Perplexity | `PERPLEXITY_API_KEY` · Enter `sonar` if browsing is unavailable. |
| Fireworks | `FIREWORKS_API_KEY` |
| Cerebras | `CEREBRAS_API_KEY` |
| Azure OpenAI | `AZURE_OPENAI_API_KEY` · Set the resource endpoint and enter your deployment name in Model. |
| Ollama | Start the server at `http://127.0.0.1:11434/v1` and choose an installed model. |
| LM Studio | Load a model and start the local server at `http://127.0.0.1:1234/v1`. |
| Custom | Set the OpenAI-compatible API base and model. Supply a key if required. |

**Example** · For Azure, replace RESOURCE in `https://RESOURCE.openai.azure.com/openai/v1`. Specify the deployment name directly. For local servers, a key is optional unless the server requires authentication.

**Troubleshooting** · For HTTP 401, verify the provider and credential. For 403, check permissions. For 404, check the endpoint and model. If Browse is unavailable, enter the exact model ID. Test checks a chat request. Model support for tools, vision and streaming varies.

[Back to contents](#contents)

### Ask a question and check spelling

Open **Brain** (**Ctrl+Shift+A**) and ask in plain English: *"why are my pods restarting on ALPHA9?"*, *"my tunnel to 6443 fails - fix it"*,
*"compare fileserver6 config on ALPHA9 and BRAVO9"*, *"make a MOP of what we did"*. Brain reads screens, runs commands, traces logs, opens sessions,
manages tunnels, SFTP, the knowledge base and the UI itself - showing each step in a timeline.

- In Brain, click a spelling suggestion to replace one word. English suggestions run locally using a frequency list derived from pyspellchecker 0.9.1 (MIT, see `dvsynq/static/vendor/spelling-LICENSE.txt`). Drafts are never silently rewritten by this feature.

> **Try it**
> Type “Plese chek the connection” and click the suggestion for one word. Review hostnames and command flags manually. Enter sends the prompt and Shift+Enter starts a new line.

![Spelling suggestions appear near the draft. Select a suggestion to apply it.](images/1.1.23/spelling.jpg)

*Spelling suggestions appear near the draft. Select a suggestion to apply it.*

[Back to contents](#contents)

### Review every AI shell command

- AI shell commands require approval in every mode. Check the target list before approving. Edits trigger a fresh review. A command runs once per approved terminal using its current shell and working directory. Output combines stdout and stderr. The terminal may show an exit-status marker. If a command times out, check the tab before considering a retry.
- Read-only still blocks changes. Auto and console `--yes` apply only to eligible non-terminal operations. Use an interactive console to approve terminal commands. Manual typing, background monitoring and file transfers retain their existing workflows.

### DVSynq Agents - approval modes
| Mode | What Brain may do |
|---|---|
| **Read-only** | Only safe reads · any change is refused. |
| **Ask before changes** (default) | Shell commands and changes require an approval card with the exact command, the reason and its impact. |
| **Auto** | Shell commands and **dangerous** actions (restarts, deletes, `rm -rf`, service stops, reboots...) always ask. |

You can edit the command in the card before approving. Rejected commands are never run.

**Privacy** · Check identifier masking in Settings. Review anything sent to a model, including terminal output, attachments and retrieved text. Masking cannot guarantee removal of all secrets.

> **Try it**
> In a clean Linux lab shell ask “Propose pwd on this tab only.” Reject the first proposal and check that nothing ran. Ask again, verify the command and approve once. Watch the terminal for the command and output. Check the shell prompt before a retry.

![An approval card for pwd in the Sandbox terminal. This example was rejected.](images/1.1.23/review.jpg)

*An approval card for pwd in the Sandbox terminal. This example was rejected.*

[Back to contents](#contents)

### Attach evidence to a conversation

**Attach files**, drag and drop, or paste a screenshot (Ctrl+V) - logs, images (vision models see them · text-only models get local OCR text),
PDF, DOCX, XLSX, PPTX, ZIP of configs, the terminal's own output (**term**).

### AI helpers everywhere
Diagnose tab, Explain selection, Analyse search results, AI in Filter lines and Compare tabs, `#` natural-language-to-command in the command bar,
quick chips (K8s health, Analyze screen, Tunnel doctor, MOP), conversation history, export (MD/TXT/JSON), regenerate, Stop.

> **Try it**
> Attach a sanitized error excerpt and ask “Quote the failing line, identify what remains unknown and propose one read-only check.” Confirm each quoted line against the source. Start a fresh conversation when changing environments.

![Attachment previews in a test conversation.](images/1.1.23/attach.jpg)

*Attachment previews in a test conversation.*

[Back to contents](#contents)

## 11. Diagnose with Insight

Tools → **Insight** offers ready-made investigations · each hands a precise question to DVSynq Brain, which investigates with read-only commands first,
cites evidence and proposes literal fixes (changes still need your approval):

- Analyze the active screen
- Why are my pods restarting?
- Root cause of Pulse warnings
- Tunnel doctor
- Certificates expiring in 30 days
- Trace an ID across tabs (merged timeline from several hosts' logs or a namespace)

> **Try it**
> Choose the trace task and search for a synthetic ID such as `REQ-1042` across the relevant tabs. Check time zones and clock drift before assuming events are sequential. Ask for the first failure and its supporting line.

![Insight provides starting points for a targeted investigation.](images/1.1.23/insight.jpg)

*Insight provides starting points for a targeted investigation.*

[Back to contents](#contents)

### Safe diagnosis

1. Select **AI → Safe diagnosis**, or choose **Safe diagnosis** in Brain. The other Insight workflows can use agent tools. Safe diagnosis has no tools or shell access.
2. Paste existing output, or select **Use last 300 lines** to copy a snapshot from the indicated tab. The snapshot keeps at most 24,000 characters. Remove unrelated data, command history and internal identifiers. Add an optional question of up to 500 characters.
3. Select **Review locally**. Check the masked question, source and numbered observations. Blank lines are omitted. Line numbers refer to the review, in input order. Pattern matches can include quoted or historical errors.
4. Stop here to keep the investigation local. Copy or save a plain-text report if needed. Review the tab title and report for private data before sharing.

**Example** · Paste `Last State: OOMKilled` followed by a line containing `CrashLoopBackOff`. Inspect both signals. The restart alone does not establish what exhausted memory.

![A sample incident with memory and restart signals. A sensitive line was removed.](images/1.1.27/safe.jpg)

*A sample incident with memory and restart signals. A sensitive line was removed.*

[Back to contents](#contents)

### Read an AI incident report

Check the displayed provider, model and host. With **auto**, the provider selects a model during analysis. If policy permits sharing, choose **Approve and send to AI**. Masking can miss private data. The model receives the displayed question and evidence with analysis instructions. Existing chat, saved credentials and other tabs are excluded from the evidence.

- Review approval is single-use and expires in five minutes. If the model or account changes, preview again.
- For each possible cause, select a line number and check the observation. A valid reference does not prove the interpretation. Compare the alternative and identify missing evidence.
- Treat all returned text as untrusted advice. No command, remediation or rollback runs from this view. Review any proposed action independently under your change process.
- If the provider fails, requests a tool or returns invalid citations, the local review remains available. Select **Edit evidence** and review again to retry.

![Sample response from a simulated provider. The citations focus the matching input lines.](images/1.1.27/findings.jpg)

*Sample response from a simulated provider. The citations focus the matching input lines.*

[Back to contents](#contents)

## 12. Search local knowledge

**Memory → Knowledge**: upload runbooks, MOPs and screenshots (↥) or drop them into `%APPDATA%\DVSynq\kb` - new and changed files are picked up automatically.
Supported: PDF (scanned ones are OCR'd locally), DOCX, XLSX, PPTX, Markdown, images (PNG/JPG/GIF/BMP/WEBP/TIFF - local OCR) and any Notepad++ text file
in any encoding and with any extension. Search shows passages with a citation `document:line (page/sheet/slide)` · click to open the document at that line.
Brain answers from your runbooks with the same citations and says so when the answer is not in them.

> **Try it**
> Add a Markdown file containing “Demo queue maintenance window is Sunday 03:00 UTC.” Search for the exact phrase. Open the citation and verify the source file and time before relying on an answer.

![A knowledge result opens at the cited passage.](images/1.1.23/citation.jpg)

*A knowledge result opens at the cited passage.*

[Back to contents](#contents)

### Reuse previous commands

**Memory → Command history** lists every command DVSynq ran or sent for you, with source (*cmdbar, flow, agent, kube, transfer, cli*), session, host
and exit code. Search, filter by source, show each command once (*unique*), click to put it in the command bar, ▶ to run it on the active tab, 📋 to copy.
Brain can search it too ("what did I run on DELTA9 last time?"), and so can `dvsynq history`.

> **Try it**
> Run `dvsynq history kubectl --unique` in PowerShell. Review the saved cluster and namespace before reusing a command. Avoid putting credentials on a command line.

![Search the local history and inspect the source before reusing a command.](images/1.1.23/history.jpg)

*Search the local history and inspect the source before reusing a command.*

[Back to contents](#contents)

## 13. Automate with Flow

- **Snippets:** saved commands by folder · click to run on the active tab, Shift+click for the ticked tabs, ★ to pin to the button bar.
  Placeholders build commands from choices: `kubectl --context {{context:alpha9-11-k8s2-oidc|alpha9-11-k8s1-oidc|charlie9-11-k8s1-oidc}} -n {{namespace}} logs {{pod}}`.
- **Macros:** tab menu → record, then replay on any tab.
- **Python scripts** (SecureCRT style): the `dt` API opens sessions, sends text, waits for prompts, runs commands and reads output.
- **MultiExec** toggle.

> **Try it**
> Save `kubectl -n {{namespace}} get pods` as a lab snippet. Supply `prod-demo` and verify the target before execution. Record a short macro with `hostname` and replay only in a compatible shell. Review Python scripts as executable code.

![A reusable snippet can take inputs at run time.](images/1.1.23/snippet.jpg)

*A reusable snippet can take inputs at run time.*

[Back to contents](#contents)

## 14. Manage credentials in Vault

Tools → **DVSynq Vault**: an identity holds a username plus a password or key file. Point many sessions at one identity and change the password once.
Secrets are encrypted with Windows DPAPI for your Windows user for saved credentials. Check logs and reports for sensitive terminal output before sharing.

> **Try it**
> Use one lab identity on two sessions. Reconnect after updating the identity and test both. Windows user protection ties stored secrets to the original account. Use protected export for migration.

![Create a reusable identity and assign it to a session.](images/1.1.23/vault.jpg)

*Create a reusable identity and assign it to a session.*

[Back to contents](#contents)

## 15. Write a method of procedure

Ask Brain to *"create a MOP of what we did"*, or Tools → **New MOP**. Exports: **TXT** (Notepad++ friendly - UTF-8 with BOM, CRLF, ASCII rules, every command
on its own line), PDF, HTML, Markdown, `.sh` and `.ps1`. Commands are always literal. Reports (health checks, sweeps) are saved as filterable HTML.
All carry the DVSynq AI footer.

> **Try it**
> Create a document called “Pod health baseline”. Include scope, prechecks, commands, expected output, stop conditions and recovery steps. Export TXT for peer review. Inspect commands and remove sensitive output before distributing an executable script.

![Create a method of procedure (MOP) from the steps of a task.](images/1.1.23/mop.jpg)

*Create a method of procedure (MOP) from the steps of a task.*

[Back to contents](#contents)

## 16. Arrange your workspace

Every panel can be resized, docked left/right/bottom, stacked as tabs, split into panes or floated as a window. Drag a panel's tab to move it, or use its ⋮ menu.
**View ▾** shows or hides panels and docks. **Focus** (**Ctrl+Shift+Z**) hides all panels. **Reset view** (**Ctrl+Shift+0**) restores the default.
The layout is saved and restored across restarts. **Layouts** saves sets of open tabs.

**Command palette** (**Ctrl+Shift+P**) finds any action, session, snippet or theme by name.

> **Try it**
> Dock Connect on the left and Brain on the right. Open your lab tabs and save their layout. Toggle focus mode twice. If a dock goes missing, reset the view with Ctrl+Shift+0.

![A workspace with docked panes and two file listings.](images/1.1.23/workspace.jpg)

*A workspace with docked panes and two file listings.*

[Back to contents](#contents)

## 17. Themes and accessibility

Toolbar **◐** or Settings → General. **12 app themes**, each with a matching terminal (CLI) scheme. Every one is checked by the tests: the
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

Settings also cover fonts, scrollback, copy-on-select, right-click paste, highlight rules, logging, keep-alive, tab colours, PuTTY/WinSCP paths and the AI provider.

![Choose an application theme and a terminal color scheme.](images/1.1.23/theme.jpg)

*Choose an application theme and a terminal color scheme.*

[Back to contents](#contents)

## 18. Command-line reference

The installer adds `dvsynq` to PATH (it is `dvsynq.cmd` next to `DVSynq.exe`). Output can be piped and redirected. Session names match the
session name or `Folder/Name`, case-insensitively · saved passwords, keys and Vault identities are used, otherwise you are asked (never echoed).

| Command | What it does |
|---|---|
| `dvsynq` | Opens the DVSynq window and returns the prompt. |
| `dvsynq connect ALPHA9` | Opens ALPHA9 in the running window (or starts DVSynq with it). |
| `dvsynq sessions` / `dvsynq sessions --json` | Lists saved sessions by folder. |
| `dvsynq kube ALPHA9 -n alpha9-prod-app-1131` | Health sweep · exit code 1 if pods are not running. |
| `dvsynq kube ALPHA9 previous -n alpha9-prod-app-1131 --pod app-fm-fileserver6-7d9f5` | Previous container logs. Other actions: `nodes pods notrunning restarts events top deploy svc pvc logs describe contexts` · `--context alpha9-11-k8s1-oidc`. |
| `dvsynq monitor ALPHA9 BRAVO9 CHARLIE9 DELTA9 --watch 30` | Pulse table (exit 0 ok / 1 warn / 2 crit without `--watch`). |
| `dvsynq sftp ALPHA9 ls /var/log` | Directory listing (falls back to SCP when there is no SFTP). |
| `dvsynq sftp ALPHA9 get /var/log/messages C:\Temp\messages` | Download. |
| `dvsynq sftp ALPHA9 put C:\Temp\fix.yaml /home/opsuser/fix.yaml` | Upload. `dvsynq scp ...` forces SCP. |
| `dvsynq ai --session ALPHA9` | Interactive DVSynq Brain chat in the console (`/reset`, `/exit`). |
| `dvsynq ask "Why are my Kubernetes pods restarting?" --session ALPHA9` | One question · tool steps and approvals in the console. |
| `dvsynq ask "Find certificates expiring in 30 days" --session ALPHA9` | Review proposed checks. |
| `dvsynq ask "Analyse these logs and identify the root cause" --attach C:\Temp\fileserver6.log` | Send a redacted log for analysis. |
| `dvsynq ask "Compare configuration across all four sites" -s ALPHA9 -s BRAVO9 -s CHARLIE9 -s DELTA9` | Compare four sessions. |
| `dvsynq ask "Generate a health check report" --session ALPHA9` | Saves an HTML report in Documents. |
| `dvsynq history kubectl --unique` | Command history · `--source agent`, `--json`. |
| `dvsynq config` / `dvsynq config --path` | Shows `dvsynq.yaml` / its path. |
| `dvsynq version` | `DVSynq AI 1.1.28`. |

**Approvals in the console:** a change prints the command, its impact and asks `approve? [y/N]`. `--yes` applies only to eligible non-terminal steps. Shell commands always require approval. Without a console (piped input) changes are rejected. `--mode readonly`, `--mode ask` or `--mode auto` overrides the mode for one run.

Use `dvsynq --help` or add `--help` after a subcommand for options. Open a fresh Windows console after installing. Use quotes around session names containing spaces.

[Back to contents](#contents)

## 19. Configuration and storage

The default user data folder is `%APPDATA%\DVSynq` (Tools → *Data folder* · `dvsynq config --path`). Override with the `DVSYNQ_HOME` environment variable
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

> **Try it**
> Open the path returned by `dvsynq config --path`. Back up your data before editing settings. Restrict access to transcripts, history, attachments and exported reports.

![Console output for configuration and backup operations.](images/1.1.23/config.jpg)

*Console output for configuration and backup operations.*

[Back to contents](#contents)

## 20. Windows keyboard shortcuts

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

![The searchable shortcut guide opens with Ctrl+/.](images/1.1.23/keys.jpg)

*The searchable shortcut guide opens with Ctrl+/.*

[Back to contents](#contents)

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
| Ctrl+plus / Ctrl+minus | Font size |
| Ctrl+S | Save in the remote editor |
| Enter / Shift+Enter | Send / new line in Brain |

**If a shortcut fails** · Click the intended pane. Check **Edit → Pass Ctrl keys to shell** and turn it off for Windows-style editing. Try the desktop window when a browser intercepts a shortcut.

[Back to contents](#contents)

## 21. Troubleshooting

| Symptom | What to do |
|---|---|
| "native window unavailable" | Install the Microsoft Edge WebView2 Runtime, or start with `DVSynq.exe --browser`. |
| AI says "no API key" | Open Settings → AI agent. Sign in or provide a key for the selected provider. Local Ollama/LM Studio need no key. |
| AI model "no longer available" | Try model *auto*, then test the connection. |
| `kubectl` asks for an OIDC login | Brain shows the device-login URL and code as a toast · finish the login in your browser and ask again. |
| Transfer says SFTP is not available | Use *Auto* or *SCP* - DVSynq falls back to SCP for hosts without the SFTP subsystem. |
| Tunnel will not start | Tunnels → Tunnel Doctor (port in use, `AllowTcpForwarding no`, unreachable destination...). |
| A panel disappeared | View ▾ → tick the panel, or Reset view (Ctrl+Shift+0). |
| `dvsynq` not found in cmd | Re-run the installer with *Add the dvsynq command to PATH*, then open a new terminal. |
| Check the install | `DVSynq.exe --smoke` (exit code 0 = OK) or `DVSynq.exe --selftest`. |

Built-in help: Memory → Knowledge contains this product's user guide, troubleshooting, tunnels and PROD quick reference, which you can search locally. Brain also needs a working model.

| Symptom | Next check |
|---|---|
| Approved command appears delayed | Inspect the target tab for a prompt, timeout or active foreground program. Verify completion before resubmitting. |
| Unexpected SSH host key | Stop and verify the change independently with the host owner. |
| No spelling suggestion | Try a common English typo in the Brain draft. Check technical terms manually. |
| Missing Kubernetes metrics | Check authorization and availability of the metrics API. Missing data does not imply zero usage. |

[Back to contents](#contents)

## 22. Release verification

This guide accompanies [v1.1.28](https://github.com/dheer629/DSyncGPT/releases/tag/v1.1.28). The two formatting examples use local terminals and sample output. The Ericli dialog uses a simulated installation. The EricAI screen is from v1.1.25. Google, Microsoft and ChatGPT examples are from v1.1.24. Other images show the same workflows in the v1.1.22 sandbox and test suite. Hostnames and service output are examples. AI test screens use controlled responses.

- [Windows build and integration tests](https://github.com/dheer629/DSyncGPT/actions/workflows/ci.yml) · Open the run for the release commit to check test results and skipped scenarios.
- [Desktop launch check](https://github.com/dheer629/DSyncGPT/actions/workflows/gui.yml) · Review the Windows executable and installer launch results.
- The local provider matrix checks request routing and authentication headers using a simulated server. Only a test with your own account can confirm access to a hosted model.
- Download **DVSynq-E2E-report.zip** or **DVSynq-GUI-launch-check.zip** from the release for test evidence. For a local check, run `DVSynq.exe --selftest` from its folder.

**Reporting a problem** · [Open an issue](https://github.com/dheer629/DSyncGPT/issues/new) with the version, Windows build, affected pane, exact steps and expected versus actual behavior. Remove access tokens, credentials, host identifiers and customer data.

![A command-line connection check from the automated release suite.](images/1.1.23/cli.jpg)

*A command-line connection check from the automated release suite.*

[Back to contents](#contents)
