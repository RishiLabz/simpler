# Apex

**A video editing skill for Codex and Claude Code.** Give it a take, a transcript, or an existing cut. Get back a review video, an edit plan, or a set of precise changes you can make on the timeline.

```text
$apex Cut demo.mp4 into a 30-second launch video. Show the result before the setup.
```

Use `$apex` in [Codex](https://developers.openai.com/codex/skills/) or `/apex` in [Claude Code](https://code.claude.com/docs/en/skills).

## Install

Clone the repository once. Keep the [apex folder](skills/apex) together so the references and renderer travel with it.

```sh
git clone https://github.com/RishiLabz/apex.git
```

Copy the skill using the block for your shell. The examples install for **Codex**. For **Claude Code**, replace `.agents/skills` with `.claude/skills` in both lines.

**Bash**

```bash
mkdir -p ~/.agents/skills
cp -R apex/skills/apex ~/.agents/skills/
```

**PowerShell**

```powershell
New-Item -ItemType Directory -Force "$HOME/.agents/skills"
Copy-Item -Recurse apex/skills/apex "$HOME/.agents/skills/"
```

For project-only use, copy the folder into the corresponding directory under your project root. Start a fresh session.

## Try it

| With | Ask Apex to |
| --- | --- |
| A transcript | “Give me two openings and a 45-second paper edit. Keep the caveat in the answer.” |
| One camera take | “Move the finished demo to the front. Render a rough cut and save the selects.” |
| An existing export | “Review this muted first. Tell me where the visuals stop making sense. Don't change files.” |
| A bigger production | “Run the full 15-role studio pass. Compare a character opening with a proof-first opening.” |

Apex tracks what the viewer wants to know and where the edit delivers the answer. For example, a product demo might open with the finished report, cut back to the messy spreadsheet, then let the transformation run uninterrupted. That last shot gives the viewer a way to judge the claim.

## What runs locally

Story planning and critique use the host agent's available inputs. The optional [rough-cut renderer](skills/apex/references/render.md) needs Python 3.10+, FFmpeg and ffprobe with H.264 encoding. It takes one compatible local MP4 or MOV and an ordered list of ranges, then writes a new MP4. It uses only the Python standard library.

```json
[[8.5, 11.0], [1.0, 4.5], [12.0, 15.0]]
```

Save the example as `selects.json`. From the checkout root, with a compatible clip at least 15 seconds long, run

```sh
python skills/apex/scripts/cut.py take.mp4 selects.json review.mp4
```

The [studio playbook](skills/apex/references/studio.md) assigns 15 roles across OpenAI and Claude when the host supports them. The skill supplies editorial instructions. Actual delegation, media perception, transcription, graphics and finishing depend on available tools and permissions. It includes no accounts, model access or auto-installer.

## Verify the checkout

```sh
python tests/check.py
```

The test generates tiny color clips in temporary storage, cuts them in reverse scene order with and without audio, and checks timing, invalid input and file protection. No sample download or API key is needed.
