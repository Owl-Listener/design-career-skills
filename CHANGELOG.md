# Changelog

## 0.2.1

### Changed

- The README and the landing page now lead with using the skills in any AI chat, then Gemini CLI, then Claude Code. Workflows are named by the word you type in a chat, with the Claude Code command beside it.

## 0.2.0

### Added

- **search-routine**, a fourth plugin for running the search week by week. Five skills: `search-brief`, `role-watch`, `application-tracker`, `tailored-application`, and `rejection-review`. Three commands: `/search-routine:start-search`, `/search-routine:weekly-review`, and `/search-routine:tailor-application`.
- **any-ai/**, each plugin written out as one file to paste into any AI chat, plus `everything.md` with all four.
- **Gemini CLI extensions** under `.gemini/extensions/`, in the same shape as the main Designer Skills collection.
- **examples/**, a worked inventory, decision record, portfolio critique, search brief, and weekly review for an invented designer.
- `scripts/build-runtimes.py`, which builds the any-ai files and the Gemini extensions from the skills.
- A check on every push that the linter passes and the built files are up to date.

### Changed

- The index phase "Search" is now "Get ready to be seen", so it is not confused with the new "Run the search".
- The README and the landing page say what the skills will not do on your behalf: nothing is sent, submitted, or posted for you.

## 0.1.0

- First release: portfolio-builder, job-search, and ai-design-bridge. Nine skills and four commands.
