# AI Agent

## Providers
OpenRouter (400+ models, free models available), OpenAI, Anthropic, Google Gemini, Groq, DeepSeek, Mistral, Ollama (local, `http://127.0.0.1:11434/v1`), LM Studio (local), any OpenAI-compatible endpoint (custom). Keys are encrypted with DPAPI. Environment variables are used when no key is saved.

## Modes
- readonly: only safe read commands (get, describe, logs, cat, grep, tail, df...).
- ask (default): changes need your approval; you can edit the command in the approval card.
- auto: only dangerous operations ask (delete, drain, restart, rm, sshd/firewall changes, scripts, file writes).

## What the agent can do
Sessions and folders, quick connect, open/close/duplicate tabs, run commands (separate exec channel with exit code, or typed into the visible terminal), parallel commands on many tabs, read the screen, wait for output, send keys (interactive menus, sudo prompts), Kubernetes health sweep, pod logs with digest, log search/digest/find, trace an ID across hosts and namespaces, SFTP list/read/write/transfer, tunnels with Tunnel Doctor (diagnose + guided fixes), network tools, snippets, macros, Python scripts, layouts, settings, external launchers, knowledge base search/save, MOP/runbook creation, HTML reports, JWT decoding.

## Privacy
Before anything is sent to the AI: private keys, tokens, JWTs, passwords and API keys are redacted. Subscriber IDs (IMSI, MSISDN, IMEI, E.164) become consistent pseudonyms (setting "mask subscriber IDs").

## Good prompts
- "Check pods in alpha9-prod-app-1152 on context alpha9-11-k8s2-oidc and explain any CrashLoopBackOff"
- "My tunnel to 6443 fails, fix it"
- "Trace session id abc123 across all open tabs"
- "Analyze /var/log/messages on this host for the last hour"
- "Make a MOP in txt and pdf of the commands we ran"
- "Open all sessions in folder PROD/ALPHA in grid view and run uptime on all"

## Explain selection
Select text in a terminal and press Ctrl+Shift+E (or right-click → Explain with AI).

## Natural language to command
In the command bar type `# show pods not running in all namespaces` and press Enter. The command is inserted for review.
