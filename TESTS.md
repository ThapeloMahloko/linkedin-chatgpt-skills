# Release checks • 12 December 2026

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

## Remaining limits

Fresh installation in another person's account, live publishing, queue changes, media uploads, native inbox access and profile changes were not tested in this release. Automated comments and messaging are excluded. The previous private prototype differs from these public instructions.

Run `python3 check.py --pack` to repeat the structural and archive checks. These checks do not call ChatGPT or a social network. To repeat the behavioural tests, use the inputs above in a fresh conversation and check the stated properties rather than exact phrasing.
