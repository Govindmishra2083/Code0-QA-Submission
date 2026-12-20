# Environment and setup

**Govind Shamsher Mishra** · Software Test Engineer Intern · Run 20–21 December 2026, IST (UTC+05:30)

| Component | Observed configuration |
| --- | --- |
| Product under test | [Code0](https://marketplace.visualstudio.com/items?itemName=frigga.code0) 2.3.5, extension ID `frigga.code0`. The UI uses CodeZero and Code-Zero. |
| Workstation | Windows 11 Home Single Language 26H2, x64, build 26300.10251 |
| Host | Existing VS Code 1.151.0 x64, build `b0a88f1ae0e77a6c2f8c67a67ff4f514ab307a97` |
| Display check | 1420 × 910 captured window, Explorer open and hidden with Ctrl+B |
| Git | 2.53.0.windows.1. Detached tag, shallow depth 12 |
| Fixture | [expressjs/express](https://github.com/expressjs/express) · [local v5.1.0](https://github.com/expressjs/express/tree/cd7d4397c398a3f3ecadeaf9ef6ac1377bd414c4) · [graph revision](https://github.com/expressjs/express/tree/43fca52d28a422c8be48fd489cbd4f2d6152bab6) |
| Chat | Code0 in the Express window, OpenRouter Auto (free). Copilot launcher without its CLI and a Codex provider setup error supplied negative paths. |

## What was exercised

1. Confirmed the installed editor version. Installed Code0 into a separate VS Code profile. The CLI logged successful signature verification and installation. Both profiles listed 2.3.5. [Selected log and version checks](../Evidence/01-setup.txt)
2. The updater held the isolated launch for 30.8 seconds. The fresh-profile onboarding case remains blocked. Used a dedicated Express window in the running editor. An existing Frigga session restored and opened [Chat](../Evidence/02-session.png). This did not exercise new-account registration or a fresh verification code.
3. Opened only the public Express checkout. Sampled local Git history and the unindexed states first. With consent, added Express to the team graph. [Index status](../Evidence/25-remote-index.png) reported `43fca52`. Git showed `refs/code0/master` at that commit and the worktree still at `cd7d439`. Git Tree can include both histories after indexing.
4. Checked provider failure and retry states. After an initial browser timeout, OpenRouter connected on the free tier. The first-message disclosure identified how public code would be processed. Prompts were scoped to Express. Screenshots exclude account identifiers and credentials.

## Reproduce the source comparisons

Use an empty destination and a VS Code profile intended for testing. Verify the actual versions before comparing results. Any team indexing requires permission from that workspace.

```powershell
code.cmd --version
code.cmd --user-data-dir .\qa-profile --extensions-dir .\qa-extensions --install-extension frigga.code0@2.3.5
code.cmd --user-data-dir .\qa-profile --extensions-dir .\qa-extensions --list-extensions --show-versions
git clone --depth 12 --branch v5.1.0 https://github.com/expressjs/express.git express
code.cmd --new-window .\express
```

Complete the Git Tree checks before adding the graph. To compare the two historical snapshots offline after downloading them, run from this submission's root. If the service now indexes a different revision, use its actual SHA to re-evaluate any discrepancy.

```powershell
git -C express fetch --no-tags origin 43fca52d28a422c8be48fd489cbd4f2d6152bab6
py Evidence/check_source.py express
```

[The script](../Evidence/check_source.py) uses Git reads and Python's standard library to extract [reference facts](../Evidence/source.txt). It does not test Express or determine whether Code0 passed. Code0 screens and source were compared separately. [Express license](../Evidence/Express-LICENSE.txt)

## Limits

One Windows workstation, one public JavaScript repository, one Code0 build. UI steps were driven through the desktop with keyboard and mouse automation. Screenshots are window or panel captures. No private repository, write action, paid model, load test or Express test suite was part of the run. Results describe this configuration. A repeat within the same index tests persistence, not a fresh reindex or a vendor patch.