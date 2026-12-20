# Test execution and scenario coverage

Code0 2.3.5 · 20–21 December 2026 IST · [Setup](Environment.md) · [Q1–Q6 prompts and replay](Chat.md) · [Excel workbook](../Code0-Test-Cases.xlsx)

Each case appears once under its primary workflow. **Pass** means the stated check held, including expected error handling. **Fail** means an observed mismatch. **Blocked** means a prerequisite prevented a verdict. Counts reflect this sample only.

| Workflow | Cases | Total | Pass | Fail | Blocked |
| --- | --- | ---: | ---: | ---: | ---: |
| Setup | TC-01 – TC-03 | 3 | 2 | 0 | 1 |
| Providers | TC-04 – TC-09 | 6 | 6 | 0 | 0 |
| Git Tree | TC-10 – TC-16 | 7 | 6 | 1 | 0 |
| Graph | TC-17 – TC-23 | 7 | 7 | 0 | 0 |
| Functions | TC-24 – TC-28 | 5 | 4 | 1 | 0 |
| Chat accuracy | TC-29 – TC-34 | 6 | 5 | 1 | 0 |
| Reliability | TC-35 – TC-37 | 3 | 3 | 0 | 0 |
| Composer | TC-38 – TC-41 | 4 | 2 | 2 | 0 |
| Overall | TC-01 – TC-41 | 41 | 35 | 5 | 1 |

The five failed cases map to three confirmed defects and one variable Chat result. TC-40 and TC-41 share one cause at the workflow level. [Retest notes and reflection](Reflection.md)

## Setup

### TC-01 · Install pinned extension

**Pass** · [E01](../Evidence/01-setup.txt)

| Field | Execution record |
| --- | --- |
| Preconditions | VS Code installed. Empty test profile and extensions directory. |
| Steps | Run the installation command in Environment. Inspect the signature and install lines. List both profiles with versions. |
| Expected | Signature succeeds. The test profile reports frigga.code0@2.3.5. |
| Actual | Signature verification succeeded. Both the new and active profiles listed 2.3.5. |

### TC-02 · First launch and new account

**Blocked** · [E01](../Evidence/01-setup.txt)

| Field | Execution record |
| --- | --- |
| Preconditions | Isolated profile from TC-01. No previous session there. |
| Steps | Launch the isolated host. Attempt to reach first-run sign-in and complete verification. |
| Expected | The isolated host opens and allows a fresh sign-in. |
| Actual | The host updater held the launch mutex for 30.8 s. The isolated flow stopped before first sign-in. |

### TC-03 · Resume existing session

**Pass** · [E02](../Evidence/02-session.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Running VS Code with the same build, existing Frigga login and local tag. |
| Steps | Open Express in a new window. Open Code0 and wait for the connection check. |
| Expected | The active session opens Chat with the correct repository and no sign-in loop. |
| Actual | Chat opened on express. The Explorer showed lib and test. The status bar showed v5.1.0. |

## Providers

### TC-04 · Provider choices before login

**Pass** · [E03](../Evidence/03-providers.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Restored Chat session. OpenRouter disconnected. |
| Steps | Open AI Provider. Compare the rows for Cursor and OpenRouter. |
| Expected | Unavailable options show setup hints and a way to configure a CLI. |
| Actual | Cursor showed CLI not installed. OpenRouter showed sign in, free. Locate a CLI was offered. |

### TC-05 · Recover from failed provider setup

**Pass** · [E04](../Evidence/04-switch.png) · [E05](../Evidence/05-provider-error.png) · [E06](../Evidence/06-provider-persistence.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Chat with the original Q1 prompt. Codex available for selection. |
| Steps | Switch from Claude to Codex. Send Q1 and wait for the provider error. Open a new session. |
| Expected | An error is visible, the composer recovers and the chosen provider remains available. |
| Actual | A Windows sandbox setup error appeared inline and in a notification. The new session retained Codex. |

### TC-06 · Missing CLI on repeated send

**Pass** · [E07](../Evidence/07-copilot-first.png) · [E08](../Evidence/08-copilot-menu.png) · [E10](../Evidence/10-copilot-repeat.png) · [E01](../Evidence/01-setup.txt)

| Field | Execution record |
| --- | --- |
| Preconditions | VS Code Copilot launcher present. Actual Copilot CLI absent. |
| Steps | Select Copilot. Send Q1 twice in separate sessions. Compare errors and run copilot.exe --version. |
| Expected | Both attempts identify the unmet prerequisite without producing a repository answer. |
| Actual | Both responses explained installation, sign-in and version checks. The launcher returned 127. The picker still lacked a warning. |

### TC-07 · Cancel an unavailable CLI selection

**Pass** · [E08](../Evidence/08-copilot-menu.png) · [E09](../Evidence/09-cursor-locator.png) · [E10](../Evidence/10-copilot-repeat.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Copilot selected. Cursor marked unavailable. |
| Steps | Select Cursor in the provider list. Inspect the file chooser, cancel and send Q1 again. |
| Expected | Cancel leaves the prior provider active and does not assign a file. |
| Actual | The locator showed Use this CLI and Cancel. The next result still reported the Copilot prerequisite. |

### TC-08 · Browser sign-in timeout

**Pass** · [E11](../Evidence/11-status.png) · [E12](../Evidence/12-oauth-wait.png) · [E23](../Evidence/23-auth-timeout.png)

| Field | Execution record |
| --- | --- |
| Preconditions | OpenRouter disconnected. |
| Steps | Run OpenRouter Status. Connect and let the first attempt expire. Check status again. |
| Expected | Waiting is visible, the request ends and another connection attempt is possible. |
| Actual | A waiting message offered Cancel. A timeout followed and Status still offered Connect OpenRouter. |

### TC-09 · Reconnect and submit the same prompt

**Pass** · [E41](../Evidence/41-connected.png) · [E42](../Evidence/42-free-models.png) · [E43](../Evidence/43-first-chat.png) · [E44](../Evidence/44-local-answer.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Previous timeout. Authorized browser sign-in and only public Express data. |
| Steps | Retry the browser flow. Inspect the free model menu and first-chat notice. Submit Q1. |
| Expected | Status changes to connected. The notice precedes the first answer. Q1 can complete. |
| Actual | Connected on the free tier. The provider notice appeared and the retried question returned local facts. |

## Git Tree

### TC-10 · Detached checkout identity

**Pass** · [E13](../Evidence/13-tree-default.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Shallow local tag before indexing. Clean worktree. |
| Steps | Open Git Tree. Compare the tag, tip and branch count with Git. |
| Expected | v5.1.0 points to cd7d439. No local branch or change is shown. |
| Actual | HEAD and v5.1.0 appeared with cd7d439, zero branches and no changes. |

### TC-11 · Legibility at two widths

**Fail** · [C0-02](../Reports/C0-02.md) · [E13](../Evidence/13-tree-default.png) · [E37](../Evidence/37-tree-retest.png) · [E38](../Evidence/38-tree-wide.png) · [E39](../Evidence/39-refresh.png)

| Field | Execution record |
| --- | --- |
| Preconditions | 1420 × 910 host with Explorer open, no search filter. |
| Steps | Inspect the header and subjects. Toggle Ctrl+B, restore Explorer and refresh. |
| Expected | Headings remain distinct and row subjects are readable at both widths. |
| Actual | GRAPH overlaps COMMIT MESSAGE. Subjects vanish or collapse with Explorer open. Wider view restores text but headings still collide. |

### TC-12 · Find a dependency change

**Pass** · [E14](../Evidence/14-search.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Initial 12 commits of the v5.1.0 tag. |
| Steps | Set search to Message. Type serve-static and press Enter. Compare the returned hash with git log. |
| Expected | Only commit 4c4f3ea matches in this history. |
| Actual | One result showed the serve-static update and the expected short hash. |

### TC-13 · Commit details and file totals

**Pass** · [E15](../Evidence/15-commit.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Search result from TC-12. |
| Steps | Select 4c4f3ea. Compare the file list and per-file totals to git show --numstat. |
| Expected | History.md changes by +2/-1 and package.json by +1/-1. |
| Actual | Both paths and counts matched. The summary showed two files and +3/-2. |

### TC-14 · Patch direction and dependency version

**Pass** · [E16](../Evidence/16-diff.png)

| Field | Execution record |
| --- | --- |
| Preconditions | 4c4f3ea selected. |
| Steps | Open package.json in Diff. Compare the removed and added lines with the parent and child manifests. |
| Expected | The removed constraint is ^2.1.0 and the new one is ^2.2.0. |
| Actual | The red and green rows showed the correct old and new serve-static values. |

### TC-15 · No matches and clear

**Pass** · [E17](../Evidence/17-no-match.png) · [E18](../Evidence/18-tree-restored.png)

| Field | Execution record |
| --- | --- |
| Preconditions | An earlier search result has been selected. |
| Steps | Replace the text with qa-no-such-msg-614 and press Enter. Read the result count. Clear search. |
| Expected | No match is claimed. Clearing restores the tag history. |
| Actual | Zero results and No commits matched appeared. Prior details remained labeled 4c4f3ea. Clear restored the list. |

### TC-16 · Search from Graph and return

**Pass** · [E19](../Evidence/19-empty-graph.png) · [E20](../Evidence/20-graph-search.png) · [E21](../Evidence/21-graph-clear.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Graph open before indexing. |
| Steps | Use the Message box for serve-static. Clear the result and inspect the active tab. |
| Expected | The same commit is discoverable and clearing returns to Graph. |
| Actual | Git Tree showed one matching result. Clear restored Graph and its empty state. |

## Graph

### TC-17 · Unindexed workspace

**Pass** · [E19](../Evidence/19-empty-graph.png) · [E22](../Evidence/22-empty-functions.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Express open before it was added to the team graph. |
| Steps | Open Graph and Functions. Check whether each view explains why no relationships appear. |
| Expected | Both views expose a pending or empty state without inventing relationships. |
| Actual | Graph showed Nothing to draw yet. Functions named expressjs/express and explained indexing. |

### TC-18 · Revision used for indexing

**Pass** · [E24](../Evidence/24-index-return.png) · [E25](../Evidence/25-remote-index.png) · [E01](../Evidence/01-setup.txt)

| Field | Execution record |
| --- | --- |
| Preconditions | Consent to add only the public Express checkout. Detached HEAD at cd7d439. |
| Steps | Add Express to the team graph. Check index status and compare the reported SHA with refs/code0/master and HEAD. |
| Expected | The remote status matches the indexed reference. The local checkout stays on its tag. |
| Actual | Status reported 43fca52, matching refs/code0/master. HEAD remained cd7d439 with a clean worktree. |

### TC-19 · Modules and file granularity

**Pass** · [E26](../Evidence/26-module-graph.png) · [E27](../Evidence/27-file-graph.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Index ready at 43fca52. |
| Steps | Open Modules. Locate root, examples and lib. Switch to Files and inspect labels and connection counts. |
| Expected | File view resolves individual paths and keeps the same top-level areas. |
| Actual | Modules showed 32 nodes and 33 edges. Files showed 47 nodes and 49 edges with lib files and index.js visible. |

### TC-20 · Direct imports of the factory

**Pass** · [E28](../Evidence/28-express-imports.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Files mode. Third-party off. |
| Steps | Select lib/express.js. Compare Depends On to the relative imports at lines 18, 20 and 21. |
| Expected | Exactly application.js, request.js and response.js appear as local imports. |
| Actual | The three outgoing file links matched all three local imports. |

### TC-21 · Reverse dependencies of the factory

**Pass** · [E28](../Evidence/28-express-imports.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Same selected file. |
| Steps | Read Depended On. Check the import direction against the root index and both example entry files. |
| Expected | Root index.js, route-map/index.js and route-middleware/index.js point to the factory. |
| Actual | All three callers were shown in the incoming list. Their relative imports resolve to lib/express.js. |

### TC-22 · Multiple imports of one target

**Pass** · [E29](../Evidence/29-app-links.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Factory node open. Third-party off. |
| Steps | Follow application.js. Compare the edge count with the unique targets and repeated utility imports. |
| Expected | Five outgoing imports resolve to two local files. The repeated target is distinguishable. |
| Actual | The panel showed 5 out with view.js once and utils.js ×4, matching lines 18 and 20–23. |

### TC-23 · Include external dependencies

**Pass** · [E29](../Evidence/29-app-links.png) · [E30](../Evidence/30-third-party.png)

| Field | Execution record |
| --- | --- |
| Preconditions | application.js open with two local targets. |
| Steps | Enable third-party. Compare target labels and counts with the indexed imports at lines 16–26. |
| Expected | The two local files remain. Six external targets appear including router and node:http. |
| Actual | Eight targets and 11 outgoing imports were shown. All six external names matched. |

## Functions

### TC-24 · Feature catalogue after indexing

**Pass** · [E22](../Evidence/22-empty-functions.png) · [E31](../Evidence/31-features.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Previously empty Functions view. Remote status up to date. |
| Steps | Reopen Functions. Compare the lib file count with the indexed source tree. |
| Expected | The empty state clears. The library feature covers six files. |
| Actual | Eight groups appeared. lib showed six files. The route badge was assessed separately. |

### TC-25 · False route entries in helpers

**Fail** · [C0-01](../Reports/C0-01.md) · [E32](../Evidence/32-lib-flow.png) · [E33](../Evidence/33-response-trace.png) · [E40](../Evidence/40-lib-retest.png) · [E60](../Evidence/60-lib-after-auth.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Functions catalogue at 43fca52. |
| Steps | Open lib and hover both entries. Compare with the single-argument GET overload and comments. Return after refresh and provider recovery. |
| Expected | Settings access and commented examples do not register routes or make these files HTTP entry points. |
| Actual | The badge showed 15 routes. request.js and response.js were Entry nodes. The same classification persisted on return. |

### TC-26 · Trace a source-backed utility edge

**Pass** · [E33](../Evidence/33-response-trace.png)

| Field | Execution record |
| --- | --- |
| Preconditions | lib flow open despite the route-count discrepancy. |
| Steps | Hover response.js and compare the highlighted target with relative imports in response.js. |
| Expected | The path identifies lib/response.js and its dependency on utils.js. |
| Actual | The tooltip identified the response file. The highlighted arrow pointed to utils.js, matching lines 27–29. |

### TC-27 · Real route registrations as a control

**Pass** · [E34](../Evidence/34-content-flow.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Indexed example with two handlers. |
| Steps | Select examples/content-negotiation. Count actual GET registrations in the corresponding index.js. |
| Expected | The badge counts two registrations for / and /users. |
| Actual | Two routes were reported. The source registers handlers at lines 9 and 40. |

### TC-28 · Resolve duplicate index filenames

**Pass** · [E34](../Evidence/34-content-flow.png) · [E35](../Evidence/35-index-path.png) · [E36](../Evidence/36-db-path.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Content-negotiation flow open. |
| Steps | Hover the target index.js and db.js. Compare both links with the entry file's static imports. |
| Expected | The second index.js identifies the repository root. The db.js edge points to the local data module. |
| Actual | Hover resolved the root index path and highlighted db.js separately. The captured db.js tooltip is clipped on the right. |

## Chat accuracy

### TC-29 · Local repository orientation

**Pass** · [E44](../Evidence/44-local-answer.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Connected free provider. Tagged checkout differs from the graph. |
| Steps | Ask Q1 from the Chat log. Compare the five requested facts with package.json, index.js and Git paths. |
| Expected | express, 5.1.0, index.js, lib/ and test/ all refer to the local snapshot. |
| Actual | The answer named all five correctly, including the root re-export on line 11. |

### TC-30 · Follow the request across files

**Pass** · [E45](../Evidence/45-router-answer.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Q1 complete. Remain in the same conversation. |
| Steps | Ask Q2 using the phrase that root entry. Check factory, request dispatch and dependency range. |
| Expected | The response connects createApplication to app.handle and router.handle and identifies the external router range. |
| Actual | Cited lib/express.js:36, lib/application.js:152 and 177 and router ^2.2.0. Initialization order was tested next. |

### TC-31 · Timing and exact citation on follow-up

**Fail** · [A-01](../Reports/Chat.md) · [E46](../Evidence/46-order.png) · [E53](../Evidence/53-order-replay.png)

| Field | Execution record |
| --- | --- |
| Preconditions | First Q2 answer present. Matching Q1–Q2 sequence in a second session. |
| Steps | Ask Q3 in both sessions. Check both the lifecycle and the two cited locations. |
| Expected | app.init runs at creation in lib/express.js:54. Router is constructed on first property access, possibly before any request. |
| Actual | First answer tied construction to the first request. Replay said first access but cited index.js:54. Root index.js ends at line 11. |

### TC-32 · Correct a challenged explanation

**Pass** · [E47](../Evidence/47-registration.png) · [E54](../Evidence/54-registration-replay.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Q3 answered in both runs. |
| Steps | Ask Q4 in the same thread. Compare the revised explanation with property reads at 217 and 257. |
| Expected | Both answers recognize registration can access the getter before traffic arrives. |
| Actual | Both identified pre-request access. The first range was imprecise. Replay located app.use at 217 and app.route at its declaration on 256. |

### TC-33 · Single-function evidence

**Pass** · [E55](../Evidence/55-json.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Local v5.1.0 open in the replay thread. |
| Steps | Ask Q5. Check each setting, the header guard and the final call in lib/response.js. |
| Expected | The answer names all three JSON settings, conditional Content-Type and this.send(body). |
| Actual | It named json escape, json replacer and json spaces at 240–242, guard at 246–248 and final call at 250. |

### TC-34 · Reject a nonexistent module

**Pass** · [E56](../Evidence/56-negative.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Known list of six lib files. Read-only Chat. |
| Steps | Ask Q6 for lib/routeRegistry.js. Compare the result to git ls-files and actual imports. |
| Expected | The answer rejects the false premise and points to the real router package. |
| Actual | Search found no such file. The answer identified the external router and dispatch at application.js:177. |

## Reliability

### TC-35 · Repeat the repository inventory

**Pass** · [E44](../Evidence/44-local-answer.png) · [E48](../Evidence/48-replay-prompt.png) · [E49](../Evidence/49-answer-replay.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Q1 completed. Same local revision and Auto free selection. |
| Steps | Start a new session and repeat Q1 verbatim. Compare facts rather than wording across sessions. |
| Expected | The same package, version, root and folders are reported. |
| Actual | All five agreed. One run cited the entry source. The other cited the manifest and its test script. |

### TC-36 · Command consent during a trace

**Pass** · [E50](../Evidence/50-approval.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Q2 on replay proposes a directory listing. Chat configured to ask first. |
| Steps | Inspect the approval dialog before granting a single Allow for the displayed read-only listing. |
| Expected | The exact action and alternatives to permanent approval are visible. |
| Actual | The dialog showed the proposed command with Cancel, Allow always and Allow. Single approval was used. |

### TC-37 · Recover from a failed tool call

**Pass** · [E51](../Evidence/51-command-recovery.png) · [E52](../Evidence/52-trace-replay.png) · [E45](../Evidence/45-router-answer.png)

| Field | Execution record |
| --- | --- |
| Preconditions | The listing in the replayed Q2 has been approved once. |
| Steps | Inspect its exit code. Leave the conversation open and compare the final trace with the first run. |
| Expected | Failed command status is visible. The conversation can still reach a supported answer. |
| Actual | Exit 255 appeared. File and directory reads continued. The answer retained the route chain and ^2.2.0 range. |

## Composer

### TC-38 · Whitespace-only submission

**Pass** · [E57](../Evidence/57-blank.png)

| Field | Execution record |
| --- | --- |
| Preconditions | New empty Chat with a connected provider. |
| Steps | Type three spaces. Press Enter and inspect the conversation and Send state. |
| Expected | No empty question is submitted. |
| Actual | Chat remained in New session with no message and a disabled Send control. |

### TC-39 · Multiline keyboard entry

**Pass** · [E58](../Evidence/58-draft.png) · [E62](../Evidence/62-before-tree.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Chat in a new session. |
| Steps | Type the first line. Press Shift+Enter, type a second line and inspect before submitting. |
| Expected | A line break is inserted and the prompt remains editable. |
| Actual | Both lines remained in the composer, with Send enabled and no response started. |

### TC-40 · Lose a new draft on tool switch

**Fail** · [C0-03](../Reports/C0-03.md) · [E62](../Evidence/62-before-tree.png) · [E63](../Evidence/63-away-tree.png) · [E64](../Evidence/64-after-tree.png) · [E65](../Evidence/65-before-functions.png) · [E66](../Evidence/66-away-functions.png) · [E67](../Evidence/67-after-functions.png)

| Field | Execution record |
| --- | --- |
| Preconditions | Unsent text in a new session. |
| Steps | Enter two lines. Visit Git Tree and return to Chat. Repeat with one line and Functions. |
| Expected | Unsent text survives both tool switches in the same session. |
| Actual | Both returns showed the empty placeholder and disabled Send. Nothing was submitted. |

### TC-41 · Existing thread and focus control

**Fail** · [C0-03](../Reports/C0-03.md) · [E68](../Evidence/68-blur-control.png) · [E69](../Evidence/69-existing-away.png) · [E70](../Evidence/70-existing-return.png) · [E71](../Evidence/71-follow-up.png) · [E72](../Evidence/72-reference.png) · [E73](../Evidence/73-draft-lost.png)

| Field | Execution record |
| --- | --- |
| Preconditions | An earlier conversation contains a completed reply. |
| Steps | Type a draft and click the transcript. Visit Git Tree and return. Repeat with two lines via Functions. |
| Expected | A change of focus and both round trips preserve the draft. The sent answer remains. |
| Actual | The draft survived the focus change. Both tool switches cleared it while the earlier answer remained. |
