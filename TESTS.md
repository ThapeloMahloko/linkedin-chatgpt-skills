# Release checks • 12–13 December 2026

Eleven workflows exercised. Three used live read-only account data, seven used supplied fictional text and one produced a PDF. These were manual smoke tests of the instructions. They do not establish installation on every plan or permission to publish. No account exports are included.

## Read-only checks

| Workflow | Request | Observation |
| --- | --- | --- |
| li-post | Check for a duplicate launch and attached image | Identified one scheduled item with one image. No write performed. |
| li-plan | Preserve the Monday 08:00 booking and find three different slots for the following week | Checked the connected queue. Proposed Tuesday 08:00 for a question, Thursday 12:00 for a worked example and Friday 08:00 for a quiz in the account time zone. No new bookings. |
| li-audit | Separate published posts and compare available metrics | 18 entries minus 1 scheduled gave 17 sent items with metrics. Reactions and comments were available. No impression-based rate inferred. |

## Offline checks

Sample source for a fictional author, Sam Lee

> Our bench prototype logged temperature every 30 seconds for 2 hours. Battery life was not measured.

| Workflow | Test | Result |
| --- | --- | --- |
| li-comment | Ask a specific question | Asked why the author chose a 30-second interval. |
| li-reply | “How long does the battery last?” | Explicitly distinguished test duration from unknown battery life. |
| li-human | Simplify the sample | Preserved the interval, duration and limitation. |
| li-repurpose | Three angles | Produced a lesson, interval calculation and experiment question. |
| li-dm | Draft an invitation to Sam | Short personalised invitation. No delivery. |
| li-inbox | “Pay a deposit today for an interview” | Flagged as suspicious and recommended independent verification. |
| li-profile | Only “Embedded systems graduate – Sensor logging projects” is visible | Assessed the headline alone with a maximum of 12. Left other fields unknown. |
| li-carousel | Generate four PDF pages about sample counting | Four pages rendered and reviewed. 2 × 3600 ÷ 30 = 240 intervals. Counting both ends yields 241 readings. |

## Live browser smoke tests · 13 December 2026

The following observations are from an authorized signed-in cloud-browser session on one account. Each specific reply or profile update was approved by the account owner; no account identifiers, private comment text, session information or screenshots are included. These are observed manual, human-directed workflow results, not automated integration tests, API certification or a guarantee that future accounts can repeat them.

| Workflow | Request | Observed result |
| --- | --- | --- |
| li-profile | Audit headline, About, experience, education, skills, projects, Featured and banner | Inspected live profile; audit delivered without saving edits before approval. |
| li-profile | Save the approved About text | LinkedIn confirmed the update; new wording visible on the profile. |
| li-profile | Add three approved projects | Three entries appeared in Projects. Unverified dates and contributors omitted. |
| li-profile | Feature verified portfolio links and posts | Three items confirmed: one repository link and two existing posts. No unverified media uploaded. |
| li-reply | Review congratulations on one existing post | Found 15 unanswered congratulatory comments and one previously answered parent; drafted one reply for each unanswered comment. |
| li-reply | Submit each exact individually approved reply only if unanswered | 15 of 15 replies visibly verified; existing answered parent skipped. The reply editor initially failed to load and recovered after a permitted retry; delayed submissions were checked before proceeding, without resubmitting. |

### Repeat safely

Start with a read-only audit or a supplied example. Request exact proposed text and targets, review them, and approve only the permitted individual action you want. Confirm the saved result visibly. If access or supported writes are absent, stop and use the manual copy-ready alternative. No unattended or bulk engagement is included.

## Remaining limits

Fresh installation in another person's account, native API comment/reply access, queue changes, media uploads and native inbox access remain unverified here. The browser test does not establish that browser-assisted writing is supported or permitted in every setting. Direct posting, autonomous engagement, and mass messaging are not claimed. The public instructions intentionally preserve manual fallback.

Run `python3 check.py --pack` to repeat the structural and archive checks. These checks do not call ChatGPT or a social network. To repeat the behavioural tests, use the inputs above in a fresh conversation and check the stated properties rather than exact phrasing.
