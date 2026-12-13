# LinkedIn skills for ChatGPT

Eleven independent skills for writing, planning and reviewing LinkedIn content. Start with one. No login, scripts or API key required for drafts from supplied text.

**v1.1 — browser-assisted workflow update (13 December 2026).** A signed-in cloud-browser session was used to verify individual, user-approved replies and profile changes on one account. This is not a LinkedIn API integration or a guarantee of browser availability. See [live test results and limits](TESTS.md#live-browser-smoke-tests--13-december-2026).

**Try it now** · [Comment drafting](skills/li-comment/SKILL.md) · [Post writing](skills/li-post/SKILL.md) · [Test results](TESTS.md)

## Install one skill

1. Open a skill below. Review the instructions, then download its raw SKILL.md. For the whole collection use GitHub’s **Code → Download ZIP** and extract it first.
2. In ChatGPT, open **Skills → Add → Upload from your computer** where available. Select the individual skill file. If your interface expects a package, use the editor to paste its instructions instead. Review the scan before enabling it.
3. Start a chat and try the example below. To use live account data, explicitly request the relevant connected tool or supported signed-in browser. Connect Buffer separately for its supported publishing and analytics actions. Review any approval prompt; the skill itself does not connect accounts. If Skills is unavailable, paste the instructions and your source in a normal conversation for a single use. This does not install the skill.

[OpenAI’s installation guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) explains workspace availability and upload controls. No universal account support or one-click installation is implied.

## Pick a task

| Skill | Example prompt |
| --- | --- |
| [li-comment](skills/li-comment/SKILL.md) | Draft one question about this post. “We logged temperature every 30 seconds for two hours.” |
| [li-post](skills/li-post/SKILL.md) | Turn my bench notes into a post. Keep it in chat. |
| [li-plan](skills/li-plan/SKILL.md) | Plan three posts next week. Monday is already booked. |
| [li-audit](skills/li-audit/SKILL.md) | Compare my published posts from this export. Show the arithmetic. |
| [li-carousel](skills/li-carousel/SKILL.md) | Make four PDF pages explaining why 240 intervals could mean 241 readings. |
| [li-dm](skills/li-dm/SKILL.md) | Write a short invitation based on this speaker bio. |
| [li-inbox](skills/li-inbox/SKILL.md) | Sort these redacted messages by urgency and flag suspicious requests. |
| [li-reply](skills/li-reply/SKILL.md) | Review this thread on my post, skip comments I already answered, and draft individual replies for approval. |
| [li-profile](skills/li-profile/SKILL.md) | Audit my profile for graduate roles. Show exact proposed changes before saving anything. |
| [li-human](skills/li-human/SKILL.md) | Simplify my draft and preserve all numbers and uncertainty. |
| [li-repurpose](skills/li-repurpose/SKILL.md) | Turn this report into a lesson, an example and a question. |

## What connects

Drafting works from material you choose to share. PDF creation needs file tools. Queue checks, live analytics and approved scheduling need a connected Buffer account with the appropriate channel permissions. No account data is bundled. A skill cannot grant permissions. Review every draft and remove confidential information.

Comments, replies and invitations stay under human control. Use manual posting unless the current service, platform rules and tool explicitly permit an individually approved action. A browser-assisted workflow may inspect an authorized account and prepare specific edits or replies; it must never bypass access controls, automate engagement, run in bulk or post without approval. If a supported action is unavailable, return copy-ready text and a link. Buffer post scheduling does not establish support for replying to existing LinkedIn comments. See [LinkedIn’s guidance](https://news.linkedin.com/2026/authentic-content-and-conversations).

### Verified browser-assisted workflows

- **li-reply:** Read an original post and its comment threads, skip already-answered parents, draft personalized replies, request approval of exact content and targets. In the live smoke test, 15 individually approved replies were posted and visibly verified. One answered thread was skipped.
- **li-profile:** Inspect visible sections, propose changes, obtain approval of exact text and project/Featured entries, then verify allowed saves. The test confirmed one About update, three project entries and three Featured items.

Do not treat these observations as authorization to repeat the writes automatically. Use the same approval and duplicate checks each time; respect any current platform and tool restrictions.

## Development

Run `python3 check.py` with Python 3.9 or later to check the package. The optional `--pack` flag also builds one ZIP per skill under dist/. No Python is needed to use the instructions. See [test scope and sample inputs](TESTS.md).

Adapted by Thapelo Mahloko from [maverickmaltin/linkedin-agent-skill](https://github.com/maverickmaltin/linkedin-agent-skill/tree/2c2bfd6e393c5fab91ba77fe19b95d52c9394667), based on [Jake Schincariol’s project](https://github.com/Jakeschincariol/linkedin-agent-skill). The original MIT notice is preserved in [LICENSE](LICENSE). Independent community project.
