# Workspace layout, hot-button toolbar and Notepad++-style tools

## Dockable workspace
- Every component is a panel: Sessions, Tunnels, Snippets, Tools, AI Agent, SFTP, Knowledge base, Documents and Search results.
- **Resize:** drag the thin splitter between a dock and the terminals, or between two stacked panes. Double-click a splitter to restore its default size.
- **Move or pin a panel:** drag its tab.
  - Drop it on the left, right or bottom edge to dock it there; a blue zone shows where it will land.
  - Drop it on another panel's tab strip to stack it as a tab.
  - Drop it in the open area to float it as a window.
- **Panel ⋮ menu** (or right-click a tab): Dock left / right / bottom, Add as tab, Split into its own pane, Float as window, Close, Reset view.
- **Floating window:** drag the title bar to move it, drag the corner to resize it, and use ⇤ / ⤓ / ⇥ to dock it back.
- **View ▾** menu: show or hide each panel, each dock, the hot-button toolbar, the button bar and the command bar. Focus terminals (Ctrl+Shift+Z) hides everything except the terminals.
- **Reset view** (⟲ button, View menu, Settings → General, command palette, or **Ctrl+Shift+0**): restores the default layout when the alignment gets messed up.
- The layout is saved automatically in `ui_layout.json` in the data folder and restored at the next launch.

## Hot-button toolbar (above the terminals)
| Button | What it does | Shortcut |
|---|---|---|
| ＋ ⧉ ⟳ ✕ | new session, duplicate, reconnect, close tab | Ctrl+Shift+N / D / W |
| Find box + Aa W .* + scope | find next / previous in the active tab; **Find all** in all / active / ticked tabs | Ctrl+Shift+H, Enter = Find all, Shift+Enter = previous |
| 🖍 ⌫ | mark all matches in every tab / clear marks | |
| 🔖 ⇡ ⇣ ☰ | toggle bookmark, previous / next bookmark, list bookmarks | Ctrl+F2, Shift+F2 / F2 |
| ⧩ | Filter lines (grep the output) | Ctrl+Shift+L |
| ⇋ | Compare tabs (diff) | Ctrl+Shift+K |
| Tт | Text workbench | Ctrl+Shift+Y |
| .* | Regex tester | |
| 📡 🔐 | Network tools, JWT decoder | |
| 💾 📋 🧹 | save output to .txt, copy output, clear scrollback | |
| A− A+ | font size | Ctrl+- / Ctrl+= |
| 📢 | MultiExec | Ctrl+Shift+M |
| ✦? ✦🔎 ✦🩺 | AI: explain selection, analyse search results, diagnose tab | Ctrl+Shift+E |

## Search results panel
- Works like Notepad++'s *Search results*: each search is one block, grouped by tab, with line numbers and highlighted matches.
- Click a line to jump to that tab and select the match. F4 / Shift+F4 go to the next / previous result.
- Older searches stay below, collapsed. Use Copy, Save, Ask AI and Clear (which also clears marks).

## Filter lines
- Options: regex, match case, invert (`grep -v`), ±N context lines, line numbers, remove duplicates. Run it on one tab or all tabs.
- Presets: Errors, Warnings, K8s problems (CrashLoopBackOff / Evicted / OOMKilled / ImagePull / Pending / 0/N ready), HTTP 4xx/5xx, IPs, Timestamps.

## Compare tabs
- Compare two tabs side by side, or pasted text.
- Turn on **ignore numbers / ages / timestamps** to compare the same `kubectl get pods` output from two sites (for example ALPHA and BRAVO) and see only structural differences.
- Export a unified `.diff`, or ask the AI to explain which differences matter.

## Text workbench
- Load the input from a selection, the tab's whole output or the clipboard. Chain operations with "⇐ use as input".
- **Lines:** sort A→Z / Z→A / numeric, remove duplicates, count duplicates (`uniq -c`), remove blank lines, trim, reverse, add line numbers, join with commas, split on , ; |, align columns.
- **Case / Encode:** UPPER / lower / Title, Base64, URL encode / decode, hex dump, strip ANSI colours, HTML escape.
- **Data:** JSON pretty / minify / → YAML, JWT decode (shows expiry), epoch → date, date → epoch, SHA-256, stats.
- **Extract:** IP addresses, URLs, error / warning lines, K8s pod names, hostnames, numbers.
- **Find / replace:** regex with `$1` groups; Column N works like `awk '{print $N}'`.

## AI agent tools for this
- `search_tabs(pattern)`: searches every tab and opens the Search results panel.
- `compare_tabs(tab_a, tab_b, ignore_numbers)`: unified diff of two tabs.
- `text_transform(op, text|tab, arg)`: deterministic versions of the workbench operations.
- `ui_action`: `reset_layout`, `show_panel`, `hide_panel`, `dock_panel('<panel>:left|right|bottom|float')`, `focus_mode`, `find_all`.
