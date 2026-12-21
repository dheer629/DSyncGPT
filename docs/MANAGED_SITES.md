# Managed sites for Windows operators

**Check the banner before working.** If it says **Unmanaged**, the existing interactive terminal is active. A production folder name, tab colour or session label does not enable the controls in this guide.

The RC5 managed Windows package enforces a separate workspace for reviewed operations on direct SSH connections. It has no interactive shell after authentication. It is designed to reduce accidental execution. A local user who can change the client, the inventory or the launch environment can bypass local controls. Keep SSH restrictions, server-side permissions and Kubernetes RBAC in place.

## Enrol an isolated workspace

1. Close all DVSynq windows, including any running tray instance. Use the qualified managed build. Older executables may start without enforcement.
2. Have the platform owner prepare an access-controlled inventory from [site-policy.example.json](site-policy.example.json). The sample uses reserved hostnames and dummy identifiers. Keep the real inventory outside Git and out of exported session bundles.
3. Use one entry per exact host, port and login. Pick PROD, DR, UAT, MODEL or LAB. Obtain SHA256 public host key fingerprints from the authorised inventory independently of the first connection. Never accept the observed fingerprint alone. Keep one pin, or two during a planned rotation. After rotation, remove the old pin and restart.
4. Leave services empty unless specific systemd units are approved for restart and reload. Omit the cluster object to disable managed Kubernetes commands. Otherwise set the approved context, API URL, UID of the kube-system namespace and explicit namespace list. Limit the operator account to the intended resources.
5. Have an administrator provision the reviewed inventory at %ProgramData%\DVSynq\site-policy.json. Grant operators read access only. Protect the directory and file against replacement. Never deploy the sample as an operational inventory.
6. Start DVSynq.exe directly or use Start-Managed.cmd. The managed package uses the Windows machine folder even when a different data directory or policy environment variable is supplied. Its default profile is %LOCALAPPDATA%\DVSynq-Managed. A missing or invalid policy locks connections. Restart after any inventory change.
7. Run this offline deployment check from the application directory. Exit 0 means a valid inventory was loaded, 42 means locked, and 2 indicates a standard build. Reject any nonzero status for rollout.

~~~powershell
$check = Start-Process .\DVSynq.exe -ArgumentList '--check-managed' -Wait -PassThru
if ($check.ExitCode -ne 0) { throw "Managed verification failed ($($check.ExitCode))" }
~~~

Source runs and ordinary builds still support unmanaged workspaces. Keep them off managed workstations. The lab archive is unsigned. See the repository Windows qualification guide before distribution.

## Run a diagnostic

Create an SSH session using the enrolled host, username and port. Do not configure startup commands, login automation, proxy commands, tunnels or jump chains. After authentication, verify the environment, site, user and host in the banner. Open **Command bar** and review one of these exact commands.

```text
hostname
hostname -f
uptime
date -u
df -h
free -m
whoami
id
uname -a
```

The review shows the command, every target and its verified host fingerprint. No shell variables, additional flags, pipelines or pasted command sequences are accepted. Raw terminal input, mirrored typing, macro playback, direct Python automation and agent command execution are unavailable on managed connections. Use the command bar for diagnostics and approved service changes. Use the Kube panel for cluster operations. Results appear inside the review dialog and close with it.

## Make an approved change

An enrolled unit can be targeted with the exact form `systemctl restart demo.service` or `systemctl reload demo.service`. Confirm only after checking the change record. Enter the displayed environment and site, for example `LAB ALPHA`. Confirmation runs the displayed operation immediately. A grant applies to a single dispatch for up to 30 seconds and closes after use. No general-purpose shell is unlocked.

Use the Kube panel to specify context and namespace. Managed mode supports Pods, Deployments, Services, PVCs, Logs, Describe, Events, Rollout restart and Scale. Pod deletion is blocked. Scale accepts whole numbers from 1 through 100. An API URL or cluster UID mismatch, failed permission check, missing deployment or failed scale dry-run stops the change. The account needs permission to read the kube-system namespace identity. The rollout restart path does not perform a server dry-run. Keep kubeconfig and the tools on the SSH host protected against changes during review and execution.

## Roll out in stages

1. Check distinct terminals from one site and one environment. Inspect the ordered list. The first entry is the canary.
2. Optionally enter literal text that must occur in standard output. The check is case-sensitive. Output is capped, so keep checks concise.
3. Run the canary and verify the result, including any service-specific health check, before proceeding. Exit code zero confirms command completion only.
4. Choose one to five subsequent hosts. They execute sequentially. Repeat the confirmation for each change group. The entire review expires after 60 seconds. For longer work, start a fresh review of only the outstanding recipients.
5. Use **Stop pending** to invalidate pending reviews across this app instance. A nonzero exit, timeout, missing expected output, disconnect or changed connection also interrupts progression. Already dispatched operations might complete. Check the last host and any previous hosts before retrying. No automatic rollback or replay occurs.

## Acceptance before operational use

Use an isolated lab first. Try an unenrolled endpoint, incorrect fingerprint, duplicate host, mixed site selection, expired review, reconnect and wrong cluster identity. Verify that no unintended work is sent. Test service recovery separately. Do not use this candidate as an enterprise release until the [Windows qualification checklist](PRODUCTION.md) and an authorised inventory review are complete.

## Verification and recovery

Managed mode continues to deny file operations. In an unmanaged workspace the file browser binds requests to the listed SSH connection. A reconnect requires a refresh. Folder transfers check the connection before each item. An in-flight copy may finish on the original connection. Review the destination before overwriting. Ordinary transfers do not provide transactional rollback.

SCP editor previews are read only. SFTP saves require a complete UTF-8 regular file up to 5 MB and server support for POSIX rename. Saves verify a staged copy, retain a sibling .bak and recheck the source before replacement. Concurrent changes between the last check and rename are still possible. Replacement creates a new inode and may change ownership, ACLs or extended attributes. Use an appropriate administrative workflow for privileged files. Clean up backups according to your retention policy.

Managed reviews and dispatch outcomes are recorded in managed-audit.jsonl under the workspace data directory. Records include UTC time, target, review identifier and command digest. They exclude command text, approval tokens and output. A dispatch without a result requires independent verification before retrying. To check an offline copy from the source tree, run `python -m dvsynq.audit PATH`. Compare the resulting digest with a separately retained checkpoint. The local chain alone cannot detect a full rewrite or deletion of the tail. This journal is separate from terminal logs and regular command history.

Last-workspace recovery skips logon actions and startup commands. Named layouts retain their configured behavior. CI verifies extracted portable files against FILES.sha256 and smoke-tests the extracted executable. The lab build is unsigned. Checksums do not authenticate the publisher.

Recovery keeps the last nonempty workspace. It skips sessions with changed destinations, missing identifiers or older checkpoints without a destination record. Open those sessions individually after checking the host. Logon actions and startup commands run on a fresh connection only. Reconnects do not replay them. Open a fresh tab if you need the configured login sequence.
