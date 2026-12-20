# Code0 QA assessment

**Govind Shamsher Mishra** · Software Test Engineer Intern · Frigga Cloud Labs · 20–21 December 2026

[Read the seven-page report](Code0-QA-Report.pdf) · [Download the Excel workbook](https://github.com/Govindmishra2083/Code0-QA-Submission/raw/refs/heads/main/Code0-Test-Cases.xlsx) · [Browse all test cases](Reports/Execution.md) · [View the evidence](Evidence/README.md)

The [Code0 VS Code extension](https://marketplace.visualstudio.com/items?itemName=frigga.code0) was tested against the public [Express repository](https://github.com/expressjs/express). Code0 traced the request path correctly in two Chat sessions. Its Functions view reported **15 routes** in two library helpers that register none. The strongest finding came from comparing those helpers with an example containing two real handlers.

| Cases | Passed | Failed | Blocked | Confirmed defects |
| ---: | ---: | ---: | ---: | ---: |
| 41 | 35 | 5 | 1 | 3 |

Five failed cases include two reproductions of the same draft-loss issue and one [variable Chat answer](Reports/Chat.md). The remaining two failures concern route classification and Git Tree layout. The isolated first-start check was blocked by the VS Code updater. An existing authenticated session supported the other tests.

## Reproducible findings

| Report | Severity | Priority | How to verify |
| --- | --- | --- | --- |
| [C0-01 · Functions reports false routes](Reports/C0-01.md) | High | P1 | Compare the [library flow](Evidence/32-lib-flow.png) with the [two-handler control](Evidence/34-content-flow.png) and the [GET overload](https://github.com/expressjs/express/blob/43fca52d28a422c8be48fd489cbd4f2d6152bab6/lib/application.js#L471-L480). |
| [C0-03 · Switching tools clears a draft](Reports/C0-03.md) | Medium | P1 | Compare the same composer [before](Evidence/71-follow-up.png) and [after](Evidence/73-draft-lost.png) visiting Functions. Four controlled round trips lost text. |
| [C0-02 · Git Tree subjects disappear](Reports/C0-02.md) | Medium | P2 | Compare [Explorer open](Evidence/37-tree-retest.png) and [Explorer hidden](Evidence/38-tree-wide.png). Extra width helps subjects while the headings still overlap. |

### A draft lost in one round trip

| Before leaving Chat | After returning from Functions |
| --- | --- |
| ![Two-line draft before switching tools](Evidence/71-follow-up.png) | ![Empty input after returning to the same conversation](Evidence/73-draft-lost.png) |

## Review guide

| Material | Contents |
| --- | --- |
| [Environment and setup](Reports/Environment.md) | Windows 11, VS Code 1.151.0, Code0 2.3.5, installation evidence, onboarding boundary and reproduction commands |
| [Coverage matrix and cases](Reports/Execution.md) | Eight workflows with preconditions, steps, expected results, actual results, statuses and evidence |
| [Five Code0 investigations](Reports/Reflection.md) | What was checked independently, retest outcomes, usability observations and one feature request |
| [Chat accuracy log](Reports/Chat.md) | Six exact prompts, a repeated four-question sequence, source links and recovery from a failed command |
| [Evidence register](Evidence/README.md) | 72 screenshots, a CLI record, timestamps and [checksums](Evidence/SHA256SUMS.txt) |

## How the evidence was checked

The local checkout was [Express v5.1.0 at cd7d439](https://github.com/expressjs/express/tree/cd7d4397c398a3f3ecadeaf9ef6ac1377bd414c4). The team graph indexed [43fca52](https://github.com/expressjs/express/tree/43fca52d28a422c8be48fd489cbd4f2d6152bab6). The [source comparison script](Evidence/check_source.py) reads both Git snapshots and produces [line-level reference facts](Evidence/source.txt). The assessment covers Code0. No Express application tests were run.

Desktop automation drove Code0 through VS Code. Responses and screenshots were compared with the source. All retests used Code0 2.3.5. No patched build was available, so the three defects remain open.