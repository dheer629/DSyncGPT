# EricAI access in DVSynq AI

**Settings → AI agent → EricAI** uses the EricAI Python client installed on your workstation. It can use the client's single sign-on (SSO) flow or its existing `ERICAI_API_KEY` environment variable. The Windows installer does not distribute the client, company configuration or credentials.

![EricAI provider and example models from the test client](images/1.1.25/ericai.jpg)

## 1. Check the client on Windows

Use your organization's approved installation of the **EricAI Python client**. Connect to the required network and activate the Python environment where EricAI already works. These PowerShell commands verify the client and request the model list.

```powershell
python -I -c "from ericai import EricAI; print('EricAI import OK')"
ericai --ericsson-test-connectivity
ericai api models.list
```

Complete the client's login prompt if it appears. Avoid sharing tokens, session files, diagnostic logs or private URLs. The model list can vary by account.

## 2. Select the Python interpreter

DVSynq looks for the installed `ericai` executable and a Python interpreter in its environment. To select a specific environment, run the following in PowerShell after activating it.

```powershell
$EricPython = (python -I -c "import sys, ericai; print(sys.executable)" | Select-Object -Last 1)
if ($LASTEXITCODE -eq 0 -and (Test-Path -LiteralPath $EricPython -PathType Leaf)) {
    [Environment]::SetEnvironmentVariable('DVSYNQ_ERICAI_PYTHON', $EricPython, 'User')
}
```

Close all DVSynq windows and reopen from the Start menu. The variable must contain the absolute path of a trusted Python executable. Python runs in isolated mode, so the client must be installed inside that environment. A client found only via `PYTHONPATH` or user site packages may be unavailable. Other DVSynq providers do not require this interpreter.

## 3. Sign in and test

1. Choose **Settings → AI agent → EricAI**. Click **Sign in with EricAI**. This asks the installed client for accessible models. Complete its SSO prompt if required. An existing session can return immediately. If `ERICAI_API_KEY` is present, the button reads **Check EricAI access**.
2. Select an accessible chat model. **Auto** prefers `mistralai/Mistral-Nemo-Instruct-2407` when listed. Otherwise it uses a single available model or asks you to choose. If catalog access is restricted, type an authorized model ID and use **Test connection**.
3. Click **Test connection**. This sends a short chat request. **Save** applies the provider and model. Start a new conversation to avoid sending previous context to a different provider.
4. Ask *“Explain the difference between a pod restart and a deployment rollout without using tools.”* The client returns a complete response. Token streaming is disabled for this integration.

For the command-line interface after saving, use a new console that inherits the same environment.

```powershell
dvsynq ask "Explain the difference between a pod restart and a deployment rollout."
```

## 4. Optional tools and access management

**Enable tool calling for compatible EricAI models** is off by default. Enable it only when both the SDK and selected model support OpenAI-style function calls. Test with a lab session and ask for a working-directory check. Review the command and target. Reject it to confirm nothing runs. Approving a shell command uses DVSynq's existing terminal approval path.

Use the organization's EricAI client to manage sign-out and account changes. DVSynq does not collect an SSO token or copy the client's credentials into its configuration export. Use the SDK's proxy and certificate settings. A timed-out request can still have reached the service.

| Symptom | Check |
|---|---|
| SDK not found | Verify the selected Python with the isolated import command above. Restart DVSynq after environment changes. |
| Sign-in requires a terminal | Complete the approved client login from PowerShell and retry **Browse**. |
| No models or HTTP 403 | Check network access, account entitlement and the selected model. |
| Chat works but tool calls fail | Disable tool calling and retry a text prompt. Check the approved SDK version. |

The public test suite uses a synthetic client in a separate Python environment. Only your authorized installation can verify corporate SSO and live model access.
