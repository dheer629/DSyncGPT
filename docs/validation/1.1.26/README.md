[DVSynq AI](../../../README.md) / Release validation

# DVSynq AI 1.1.26 on the test bench

[Release commit](https://github.com/dheer629/DSyncGPT/commit/82376b984cb85374bc441be07d7a3c963908f98c) · [Windows build and end-to-end tests](https://github.com/dheer629/DSyncGPT/actions/runs/50315986599) · [Windows launch tests](https://github.com/dheer629/DSyncGPT/actions/runs/50315986778) · [Original results ZIP](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/DVSynq-E2E-report.zip)

![Two local terminals checking four release downloads and counting the tests](live/workspace.png)

The left terminal checked the downloaded installer, portable ZIP, PDF and offline guide against the release manifest. The right terminal read the six JSON reports. The screenshots below come from isolated lab accounts and local files. No production access was required.

## Results by workflow

Each suite links to the individual scenarios, the checks behind each result and the corresponding capture. A scenario can contain several checks. The total excludes the separate Python, Windows launch and follow-up checks.

| Suite | Scenarios passed | Checks passed |
|:---|---:|---:|
| [Terminal and workspace](ui.md) | 68 | 199 |
| [Operations and CLI](dvsynq.md) | 47 | 208 |
| [SSH forwarding and imports](tunnels.md) | 11 | 59 |
| [Local document search](rag.md) | 12 | 46 |
| [Text files and optical character recognition](npp_ocr.md) | 13 | 75 |
| [AI protocols and command approval](ai.md) | 16 | 74 |
| **Total** | **167** | **661** |

All six reports recorded zero page errors. The [Windows job](https://github.com/dheer629/DSyncGPT/actions/runs/50315986599/job/155206080754) separately reported 134 Python tests passed and six skipped. A fresh Linux run returned 137 passed and three skipped. Its skips required Windows clipboard access, Windows CMD or a dedicated SSH agent test server.

## Follow a command from approval to output

The follow-up exercised the Brain command tool directly in a local terminal using published release files. It did not contact a hosted model.

1. [Inspect the proposed command](live/approval.png). The card identifies the release ZIP and the target terminal.
2. [Reject the ZIP command](live/rejected.png). No ZIP digest appeared in the terminal.
3. [Approve the installer command](live/approved.png). The visible terminal returned exit code 0 and the installer digest below. It matched [SHA256SUMS.txt](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/SHA256SUMS.txt).

```text
2b284497c167d0d34ba0a979e145fc333f2b3cb44daa6420b9717cde494526a1  DVSynq-Setup-1.1.26.exe
```

See the same release output in [Find and Replace](live/replace.png) and [Page view](live/reader.png). The [spelling example](live/spelling.png) shows local suggestions before sending a message.

## What was exercised

- **Real services in a lab.** OpenSSH, SFTP, SCP, a web server behind SSH forwards, and a Kubernetes cluster created with kind. The accounts, faults and workload data were created for the run. Three tabs can share a host.
- **Real file operations on test inputs.** Generated runbooks, sample images, editor files and binary transfers. The local follow-up used the four published downloads above.
- **Simulated integrations.** The HTTP provider matrix used a local protocol server. The live OpenRouter step was skipped because its CI credential was absent. EricAI used a test SDK. The Windows Ericli test used a sample CMD launcher.
- **Outside this evidence.** Live Google, Microsoft and corporate sign-in, paid model calls, physical serial devices, external RDP or VNC desktops and customer networks remain unverified here. The [user guide](../../USER_GUIDE.md) covers setup separately.

## Recheck the counts

Download and extract the [results ZIP](https://github.com/dheer629/DSyncGPT/releases/download/v1.1.26/DVSynq-E2E-report.zip). Save [verify.py](verify.py) in the extracted folder beside the six suite directories and run `python verify.py` with Python 3.12. It checks status, each assertion, browser errors and capture presence. It reads existing results without rerunning the services. The [workflow](https://github.com/dheer629/DSyncGPT/blob/v1.1.26/.github/workflows/ci.yml) records how the original lab was provisioned.

The reviewed archive has SHA-256 `a2159cd3e7b0252220065a0fea1c4fe9841fd26c6c20493f78904d7e62a0f29b`. Compare this value if the release asset changes.
