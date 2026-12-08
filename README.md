# Design Career Skills

Free skills for designers between jobs. They work in whichever AI you already use: Gemini, ChatGPT, Claude, or any other. They help you show your past work, run the search week by week, prepare for interviews, and see where your skills fit in AI product design.

**14 skills and 7 workflows in 4 parts.** Paste them into any AI chat, or install them in Gemini CLI or Claude Code. Part of the [Designer Skills suite](https://github.com/Owl-Listener/designer-skills).

Not sure where to begin? Read the [skill index](./INDEX.md), which is arranged by the situation you're in. Want to see what comes back before you start? Look at the [examples](./examples/).

## Try these first

Each one is a file you paste into your AI, and then a word you type.

| If you're thinking | Paste this file | Then type |
| --- | --- | --- |
| "I have nothing to show." | [portfolio-builder.md](./any-ai/portfolio-builder.md) | `start-portfolio` |
| "The search has no shape." | [search-routine.md](./any-ai/search-routine.md) | `start-search` |
| "I'm not getting replies." | [job-search.md](./any-ai/job-search.md) | `critique-portfolio` |
| "I'm wondering about AI product work." | [ai-design-bridge.md](./any-ai/ai-design-bridge.md) | `map-my-skills` |

## Getting started (no coding needed)

There are three ways in. The first works with any AI, so start there unless you already use one of the other two.

### In any AI chat: Gemini, ChatGPT, Claude, or another

1. Open the [any-ai](./any-ai/) folder and copy the file for the part you want.
2. Paste it into a new chat, or attach it.
3. Type the name of a workflow, for example `start-portfolio`.

If your AI lets you save standing instructions, such as a Gem, a project, or a custom assistant, put the file there and you won't need to paste it again. The [any-ai README](./any-ai/README.md) says what else changes when you work in a chat.

### In Gemini CLI

Each part is also a Gemini CLI extension. From your project root:

```
git clone https://github.com/Owl-Listener/design-career-skills /tmp/design-career-skills
mkdir -p .gemini/extensions
cp -r /tmp/design-career-skills/.gemini/extensions/. .gemini/extensions/
```

Then ask for a workflow by name, for example "run start-portfolio".

### In Claude Code

Each part is also a Claude Code plugin, and the workflows become slash commands.

1. **Add this collection.** Type this and press enter:

   ```
   /plugin marketplace add Owl-Listener/design-career-skills
   ```

2. **Pick what you want.** Type `/plugin`, open the **Discover** tab, tick the parts you want, and press enter.
3. **Run a workflow.** Type its command, for example `/portfolio-builder:start-portfolio`.

## The four parts

| Part | Skills | Workflows | What it does |
| --- | --- | --- | --- |
| portfolio-builder | 3 | 1 | Turns past work into a portfolio that shows decisions, including work you can no longer access or cannot show in full. |
| search-routine | 5 | 3 | Runs the search week by week: a one-page brief, a regular watch for roles, a tracker with reasons, truthful tailored applications, and a routine for rejections. |
| job-search | 3 | 2 | Critiques your portfolio from the hiring side, runs practice interviews, and helps you talk about a redundancy. |
| ai-design-bridge | 3 | 1 | Maps your existing skills onto AI product design, plans what to learn, and scopes a first tool to build. |

### All workflows

Type the name in a chat. In Claude Code, type the command.

| In a chat, type | In Claude Code | What it does |
| --- | --- | --- |
| `start-portfolio` | `/portfolio-builder:start-portfolio` | Build a first portfolio from memory: work inventory, project selection, decision records, a confidentiality pass, and a ready-to-publish folder. |
| `start-search` | `/search-routine:start-search` | Set up the search: a one-page brief, a list of sources to watch, a first list of roles, and a tracker ready to fill. |
| `weekly-review` | `/search-routine:weekly-review` | Run the week: tracker updates, new roles against the brief, a look at any rejections, a pattern check every fourth week, and three actions. |
| `tailor-application` | `/search-routine:tailor-application` | Prepare one application: advert reading, evidence mapping, a tailored CV and cover note, and a list of every change for you to approve. |
| `critique-portfolio` | `/job-search:critique-portfolio` | Review a portfolio from the hiring side: first-pass read, full read of the strongest project, level calibration, and a ranked fix list. |
| `mock-interview` | `/job-search:mock-interview` | Run a practice interview: round selection, live questions with follow-ups, feedback after each answer, and a summary of what to work on. |
| `map-my-skills` | `/ai-design-bridge:map-my-skills` | Plan a move toward AI product design: skills interview, a transfer map across six areas, a learning path, and a first-tool brief. |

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
