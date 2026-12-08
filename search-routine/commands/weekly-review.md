---
description: Run the weekly search review end to end — tracker updates, new roles against the brief, a look at any rejections, a pattern check, and three actions for the week.
argument-hint: "[what changed since last week, e.g., 'two rejections, one interview booked']"
---
# /weekly-review
Run the weekly search review end to end — tracker updates, new roles against the brief, a look at any rejections, a pattern check, and three actions for the week.
## Steps
1. **Update** — Ask what happened since the last review and update each row, closing any that have passed the silence date, using `application-tracker` skill.
2. **Watch** — Report roles advertised since the last review, ten at most, using `role-watch` skill.
3. **Rejections** — Take each new rejection or closed silence through the short routine using `rejection-review` skill.
4. **Patterns** — Every fourth week, read the whole table and report the four patterns with their counts using `application-tracker` skill.
5. **Brief check** — If a pattern contradicts the brief, ask which should change and update the page using `search-brief` skill.
6. **Plan** — Agree three actions for the coming week, at least one of which involves a person and not an advert, and enter them as next steps using `application-tracker` skill.
## Output
An updated tracker, a list of new roles with fit and misfit lines, a note on each rejection, and three dated actions for the week. Every fourth week the review also includes the pattern report and any agreed change to the brief.
Consider following up with a practice interview if one has been booked.
