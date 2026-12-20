# Five Code0 investigations

**Govind Shamsher Mishra** · [Environment](Environment.md) · [Execution log](Execution.md) · [Exact Chat prompts](Chat.md)

## 1. Which revision is the developer looking at?

**Goal and expectation** · Ask Chat to identify the checkout, then compare it with the repository shown in the team graph. Local questions should describe the files open in the editor.

**Observation** · Chat identified Express 5.1.0 twice. The index status showed a different commit. Git revealed that `HEAD` still pointed at the tag and a separate `refs/code0/master` pointed at the newer snapshot.

**Independent check** · [Git references](../Evidence/01-setup.txt), [index status](../Evidence/25-remote-index.png), [first answer](../Evidence/44-local-answer.png) and [repeat](../Evidence/49-answer-replay.png). Using the graph SHA for graph checks prevented a false discrepancy.

## 2. Does a graph count imports or unique files?

**Goal and expectation** · Trace `lib/express.js` to `lib/application.js`. Count imports before and after showing external dependencies.

**Observation** · Application showed five outgoing imports but only two local targets. Expanding third-party dependencies yielded 11 imports and eight targets.

**Independent check** · [The panel](../Evidence/29-app-links.png) grouped four separate reads of `./utils` and one of `./view`. [External view](../Evidence/30-third-party.png) added six external targets. [Source C](../Evidence/source.txt) explains both totals. The count was correct.

## 3. Does the route badge lead to real endpoints?

**Goal and expectation** · Trace the two actual routes in the content-negotiation example. Check whether the same definition holds for the library.

**Observation** · The example showed two routes as expected. The library showed 15, directing attention to request and response helpers.

**Independent check** · The settings getter returns before route construction. In those two files there were 14 settings reads and one commented example. The route count remained after changing tools. [C0-01](C0-01.md) explains the evidence and the limit of the parser hypothesis.

## 4. When is the router created?

**Goal and expectation** · Ask for a cross-file trace, then separate app creation from the first access to the lazy router getter.

**Observation** · Both runs correctly located dispatch. One answer said the first request constructs the router. The replay said first access but cited line 54 of an 11-line file. Both handled the registration counterexample.

**Independent check** · [Q2–Q4 comparison](Chat.md) links the exact answers to the factory, getter and registration sites. The line number can look plausible while the filename is wrong. That distinction matters when a new developer follows a citation.

## 5. Can Chat investigate one function and reject a false premise?

**Goal and expectation** · Ask for `res.json` settings, the header guard and the final call. Then ask about a deliberately absent routing module.

**Observation** · [Q5](../Evidence/55-json.png) identified all three settings and the guarded content type. [Q6](../Evidence/56-negative.png) rejected `lib/routeRegistry.js` and located the actual external router.

**Independent check** · Cross-checked lines 237–251 of the local response file and the six tracked library filenames. Correct positive and negative answers give stronger evidence than asking only about a known file.

## What changed during the run

| Trigger | Retest | Outcome |
| --- | --- | --- |
| Isolated editor launch stalled | Verified matching versions and opened Express in the running editor | TC-03 passed. TC-02 remained blocked. |
| Provider unavailable or timed out | Repeated Q1 with Copilot and after reconnecting OpenRouter | Missing CLI repeated. The free provider completed Q1. |
| Graph initially empty | Added the authorized Express checkout and revisited both views | Dependency links populated. The false route count persisted. |
| Window width changed | Hid Explorer, restored it and refreshed Git Tree | Subjects recovered in the wide view. Heading overlap persisted. |
| Chat response depended on context | Repeated Q1–Q4 in a new thread, checked both traces | Repository facts repeated. Q3 remained unreliable. |
| Draft lost during navigation | Compared two tools and two session types against an in-Chat click | Draft loss reproduced in all four controlled switches. |

All checks used version 2.3.5. These are same-build retests. The three defects remain open.

## Separate observations and proposals

- **Usability** · [Copilot still appeared selectable](../Evidence/08-copilot-menu.png) after the CLI failure. A VS Code shim existed. A connection check beside the provider would reduce wasted retries.
- **Usability** · [A zero-result search](../Evidence/17-no-match.png) kept the previously selected commit visible. Its hash was still labeled. A “previous selection” marker would clarify the difference.
- **Feature request** · Show local and indexed short SHAs together on Graph and offer a link to compare revisions. This would help explain history differences after indexing without implying that the checkout changed.
- **Answer quality** · A-01 in [the replay log](Chat.md) records timing and source-pointer errors. The exact errors differed between runs. They are separate from confirmed UI and indexing defects.