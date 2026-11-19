# Design Career Skills

Free skills for designers between jobs. They run inside an AI assistant and help you show your past work, prepare for the search, and see where your skills fit in AI product design.

**9 skills and 4 commands across 3 plugins.** Part of the [Designer Skills suite](https://github.com/Owl-Listener/designer-skills).

Not sure where to begin? Read the [skill index](./INDEX.md), which is arranged by the situation you're in.

## Try these first

**I have nothing to show.** Answer questions about your past work and get a portfolio folder back.

```
/portfolio-builder:start-portfolio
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

1. **Get Claude Code.** It's an app from Anthropic (claude.com). Download it, sign in, and open it.
2. **Add this collection.** Type this and press enter:

   ```
   /plugin marketplace add Owl-Listener/design-career-skills
   ```

3. **Pick what you want.** Type `/plugin`, open the **Discover** tab, tick the plugins you want, and press enter.

## Plugins

| Plugin | Skills | Commands | What it does |
| --- | --- | --- | --- |
| portfolio-builder | 3 | 1 | Turns past work into a portfolio that shows decisions, including work you can no longer access or cannot show in full. |
| job-search | 3 | 2 | Critiques your portfolio from the hiring side, runs practice interviews, and helps you talk about a redundancy. |
| ai-design-bridge | 3 | 1 | Maps your existing skills onto AI product design, plans what to learn, and scopes a first tool to build. |

### All commands

| Command | What it does |
| --- | --- |
| `/portfolio-builder:start-portfolio` | Build a first portfolio from memory: work inventory, project selection, decision records, a confidentiality pass, and a ready-to-publish folder. |
| `/job-search:critique-portfolio` | Review a portfolio from the hiring side: first-pass read, full read of the strongest project, level calibration, and a ranked fix list. |
| `/job-search:mock-interview` | Run a practice interview: round selection, live questions with follow-ups, feedback after each answer, and a summary of what to work on. |
| `/ai-design-bridge:map-my-skills` | Plan a move toward AI product design: skills interview, a transfer map across six areas, a learning path, and a first-tool brief. |

## What these skills will not do

- **They will not invent results.** Every skill is written to refuse made-up metrics and inflated claims. If you don't remember a number, the portfolio says so.
- **They will not promise a job.** They help you prepare and present. Hiring depends on much that no tool controls.
- **They are not legal or financial advice.** For severance, notice, or contract questions, talk to an employment adviser in your country.
- **They are not counselling.** Losing a job is hard. Please also lean on people you trust.

## Contributing

Open an issue before proposing a new skill or command. The rules are the same as the main collection: see [CONTRIBUTING.md](https://github.com/Owl-Listener/designer-skills/blob/main/CONTRIBUTING.md). Run `python3 scripts/lint-frontmatter.py` before opening a pull request.

If you have been through a redundancy, or you hire designers, your corrections are especially welcome.

## Licence

MIT. Fork it, adapt it, share it.
