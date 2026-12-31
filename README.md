# Skill Radar for Claude

Stop chasing AI updates. Skill Radar checks what's new, compares it with your work and the tools you already have, and gives you one verdict: Add, Replace, Borrow or Skip.

Skip is the default, because most new tools won't matter to you.

## Why I built it

New AI tools and updates kept coming up in reels, and I had to go through each one to see if it mattered. Then I counted what I had already installed: 189 skills. 33 of them were for lawyers. I run operations.

Claude reads the name and description of your installed skills in every session, used or not. Written out in full, mine came to about 16,800 tokens, and the legal ones were about 3,100 of that. (Estimate at 4 characters per token, December 2026. Some apps shorten long descriptions, so the real figure can be lower.)

## What it does

| You say | You get |
|---|---|
| `skill radar:` and a link | A verdict on that tool, with the reason and the cost |
| `skill radar weekly` | Up to 5 changes from the last 7 days that matter to you, or "nothing this week" |
| `skill radar trim` | Skills you could switch off, with estimated tokens saved where Claude can see your skill files |

It never installs, edits or removes anything without your yes.

## Example

This is a real case. I shared a reel showing lifelike 3D skin and hands "from a single prompt".

> Skip. The reel runs on the creator's own in-house engine, and the code uses CUDA, which needs an NVIDIA card. Your laptop doesn't have one. The face and hand were existing 3D models. The video tools you already have cover realistic people.

## Add it to Claude chat

1. Download [skill-radar-skill.zip](skill-radar-skill.zip). Don't unzip it.
2. In Claude, open **Plugins** in the sidebar, then choose **Add > Upload plugin** and pick the file. If your sidebar says **Customize** instead, go to **Customize > Skills > + > Create skill > Upload a skill**.
3. Start a new chat and type `skill radar:` followed by a link.

Skills need code execution turned on in Claude's settings, under **Capabilities**. On a work account, your admin may control this.

Don't want to install anything? Use the [copy-paste prompt](copy-paste-prompt.md).

## Add it to Claude Code

Copy the folder `skill/skill-radar` into `~/.claude/skills/`, then start a new session.

## Make it weekly

If your Claude app has scheduled tasks, ask: "Run skill radar weekly every Saturday at 10 am." Each run uses your normal Claude usage.

## See what your skills cost

The script needs only Python. It reads your skill files and sends nothing anywhere.

```
python skill/skill-radar/scripts/skill_cost.py
python skill/skill-radar/scripts/skill_cost.py --remove skill-one,skill-two
```

## What it won't do

- It can't read every Instagram or LinkedIn post, so it works mostly from websites and repos.
- Trimming skills makes each session start lighter. It won't cut your whole bill, because most tokens go into the work itself.
- It can miss things. For a decision that matters, open the link it gives you.

If you only want usage statistics in Claude Code, look at the built-in `/skill-doctor` or [skills-janitor](https://github.com/khendzel/skills-janitor). Skill Radar is for the question before that: is this new thing worth it for me?

## License

Free to use, change and share under the [MIT License](LICENSE).

Skill Radar is an independent project. It is not made or endorsed by Anthropic.
