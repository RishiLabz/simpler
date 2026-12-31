# Simpler

Turn a rough idea into a prompt you can paste into any AI tool. Simpler keeps your intent, language, and constraints. It works across subjects, from a quick email to a complex engineering task.

**In Codex** use `$simpler`. **In Claude Code** use `/simpler`. Put your idea after the name, or ask it to improve your previous message.

## See the difference

**You type**

> $simpler make me the world's best prompt to compare these laptops for college, i take the train every day and have 800 max, only use these listings

**You get**

> Compare the laptops in the supplied listings for a college student who commutes by train every day. Treat 800 as a hard budget. Use only the listings. Compare price, weight, and battery life where available, and flag missing details. Recommend the best fit and explain the main tradeoff. If none fit the budget, say so.

The output is the rewritten prompt. Simpler leaves the underlying task for you to run when ready.

## Install

Clone the repository, then copy [the skill folder](skills/simpler) into the location for your client. No packages, API keys, or setup scripts are required by the skill.

```sh
git clone https://github.com/RishiLabz/simpler.git
```

| Client | Copy `simpler/skills/simpler` to | Invoke |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/simpler` | `$simpler` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/simpler` | `/simpler` |

For project-only use, replace `~` with your project root. Start a fresh session after copying. The destination folder should contain [SKILL.md](skills/simpler/SKILL.md) directly.

## Try it

- `$simpler Improve my last prompt. Keep it under 60 words.`
- `/simpler Make a prompt for a watercolor poster of a rainy market. No text.`
- `$simpler Turn this bug report into a coding prompt. Keep the public API unchanged.`
- `/simpler Rewrite this in Spanish and give me two versions, one formal and one casual.`

By default, Simpler returns one prompt without a preamble. If two requirements conflict, it asks one focused question. It leaves a clear prompt alone.

## Check the skill

Run `python tests/verify.py` from the repository root to check packaging and local links. Use the [behavioral cases](tests/cases.md) to evaluate an agent's actual rewrites.
