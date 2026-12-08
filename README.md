# Design Career Skills

Free skills for designers between jobs. They run inside an AI assistant and help you show your past work, run the search week by week, prepare for interviews, and see where your skills fit in AI product design.

**14 skills and 7 commands across 4 plugins.** Part of the [Designer Skills suite](https://github.com/Owl-Listener/designer-skills).

Not sure where to begin? Read the [skill index](./INDEX.md), which is arranged by the situation you're in. Want to see what comes back before you start? Look at the [examples](./examples/).

## Try these first

**I have nothing to show.** Answer questions about your past work and get a portfolio folder back.

```
/portfolio-builder:start-portfolio
```

**The search has no shape.** Write down what you want, get a first list of roles, and set up a tracker.

```
/search-routine:start-search
```

**I'm not getting replies.** Have your portfolio read the way a hiring manager reads it.

```
/job-search:critique-portfolio
```

**I'm wondering about AI product work.** See what you already have and what to learn.

```
/ai-design-bridge:map-my-skills
```

## Getting started (no coding needed)

There are three ways in. Pick the one that matches the AI you already use.

### Use it in Claude Code

1. **Get Claude Code.** It's an app from Anthropic (claude.com). Download it, sign in, and open it.
2. **Add this collection.** Type this and press enter:

   ```
   /plugin marketplace add Owl-Listener/design-career-skills
   ```

3. **Pick what you want.** Type `/plugin`, open the **Discover** tab, tick the plugins you want, and press enter.

### Use it in any AI chat

Each plugin is also written out as one file you can paste into whichever AI you use.

1. Open the [any-ai](./any-ai/) folder and copy the file for the part you want.
2. Paste it into a new chat, or attach it.
3. Type the name of a workflow, for example `start-portfolio`.

The [any-ai README](./any-ai/README.md) says what changes when you work this way.

### Use it in Gemini CLI

Each plugin is also a Gemini CLI extension. From your project root:

```
git clone https://github.com/Owl-Listener/design-career-skills /tmp/design-career-skills
mkdir -p .gemini/extensions
cp -r /tmp/design-career-skills/.gemini/extensions/. .gemini/extensions/
```

## Plugins

| Plugin | Skills | Commands | What it does |
| --- | --- | --- | --- |
| portfolio-builder | 3 | 1 | Turns past work into a portfolio that shows decisions, including work you can no longer access or cannot show in full. |
| search-routine | 5 | 3 | Runs the search week by week: a one-page brief, a regular watch for roles, a tracker with reasons, truthful tailored applications, and a routine for rejections. |
| job-search | 3 | 2 | Critiques your portfolio from the hiring side, runs practice interviews, and helps you talk about a redundancy. |
| ai-design-bridge | 3 | 1 | Maps your existing skills onto AI product design, plans what to learn, and scopes a first tool to build. |

### All commands

| Command | What it does |
| --- | --- |
| `/portfolio-builder:start-portfolio` | Build a first portfolio from memory: work inventory, project selection, decision records, a confidentiality pass, and a ready-to-publish folder. |
| `/search-routine:start-search` | Set up the search: a one-page brief, a list of sources to watch, a first list of roles, and a tracker ready to fill. |
| `/search-routine:weekly-review` | Run the week: tracker updates, new roles against the brief, a look at any rejections, a pattern check every fourth week, and three actions. |
| `/search-routine:tailor-application` | Prepare one application: advert reading, evidence mapping, a tailored CV and cover note, and a list of every change for you to approve. |
| `/job-search:critique-portfolio` | Review a portfolio from the hiring side: first-pass read, full read of the strongest project, level calibration, and a ranked fix list. |
| `/job-search:mock-interview` | Run a practice interview: round selection, live questions with follow-ups, feedback after each answer, and a summary of what to work on. |
| `/ai-design-bridge:map-my-skills` | Plan a move toward AI product design: skills interview, a transfer map across six areas, a learning path, and a first-tool brief. |

## What these skills will not do

- **They will not invent results.** Every skill is written to refuse made-up metrics and inflated claims. If you don't remember a number, the portfolio says so.
- **They will not apply for you.** Nothing is sent, submitted, or posted on your behalf. You send your own applications and messages, and you approve every change to your CV.
- **They will not promise a job.** They help you prepare and present. Hiring depends on much that no tool controls.
- **They are not legal or financial advice.** For severance, notice, or contract questions, talk to an employment adviser in your country.
- **They are not counselling.** Losing a job is hard. Please also lean on people you trust, and talk to your doctor or a local helpline if it becomes more than a bad week.

## Related

[Looking for Work](https://feltlabs.design/zines/looking-for-work) is a free zine by the same author. It has links for a job search sorted by country, and pages to fill in. It covers what these skills leave out: your rights, where the jobs are advertised, and where to find people.

## Contributing

Open an issue before proposing a new skill or command. The rules are the same as the main collection: see [CONTRIBUTING.md](https://github.com/Owl-Listener/designer-skills/blob/main/CONTRIBUTING.md). Before opening a pull request, run:

```
python3 scripts/lint-frontmatter.py
python3 scripts/generate-index.py
python3 scripts/build-runtimes.py
```

The files in `any-ai/` and `.gemini/extensions/` are built from the skills by the last of those. Please don't edit them by hand.

If you have been through a redundancy, or you hire designers, your corrections are especially welcome.

## Licence

MIT. Fork it, adapt it, share it.
