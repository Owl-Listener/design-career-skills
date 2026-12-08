#!/usr/bin/env python3
"""Build the two forms of this collection that are not Claude Code plugins.

Run after adding or changing any skill or command:
    python3 scripts/build-runtimes.py

It reads the skills and commands on disk and writes:

  .gemini/extensions/<plugin>/gemini-extension.json
  .gemini/extensions/<plugin>/GEMINI.md
      Each plugin as a Gemini CLI extension, in the same shape the main
      Designer Skills collection uses.

  any-ai/<plugin>.md
  any-ai/everything.md
      Each plugin as one plain file a person can paste into, or attach to,
      any AI chat. A chat has no slash commands, so the workflows are written
      out in full and started by name.

Nothing here is written by hand. Change a SKILL.md or a command, run this,
and commit the result. In CI this runs and then `git diff --exit-code` fails
when the built files are out of date.

    python3 scripts/build-runtimes.py --check   # exit 1 if anything would change
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GEMINI = ROOT / ".gemini" / "extensions"
ANY_AI = ROOT / "any-ai"

# Rules every skill in this collection already keeps. They are repeated at the
# top of each pasted file because a chat reads the file once, from the top.
HOUSE_RULES = """\
Rules that hold for everything below:

- Ask one question at a time and wait for the answer.
- Never invent results, numbers, experience, or job adverts. If something is not known, say so.
- Never send, submit, post, or sign up for anything on the designer's behalf. The designer sends their own applications and messages.
- If you cannot do something in this chat, such as open a web page or save a file, say so and work from what the designer pastes in.
- These skills are not legal, financial, or medical advice, and they are not counselling."""


def _plugins() -> list[dict]:
    """Plugins in the order the marketplace lists them, with their manifests."""
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    out = []
    for entry in market["plugins"]:
        manifest = json.loads(
            (ROOT / entry["name"] / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")
        )
        out.append(manifest)
    return out


def _split(path: Path) -> tuple[dict, str]:
    """Return (frontmatter fields, body) for a skill or command file."""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"ERROR: {path.relative_to(ROOT)} has no frontmatter")
    fields = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip().strip('"')
    return fields, m.group(2).strip()


def _skills(plugin: str) -> list[Path]:
    return sorted((ROOT / plugin / "skills").glob("*/SKILL.md"))


def _commands(plugin: str) -> list[Path]:
    return sorted((ROOT / plugin / "commands").glob("*.md"))


def _title(plugin: str) -> str:
    return plugin.replace("-", " ").title().replace("Ai ", "AI ")


def _gemini_context(manifest: dict) -> str:
    plugin = manifest["name"]
    parts = [
        f"# {plugin}",
        "",
        manifest["description"],
        "",
        "You are an expert design assistant with the following skills available.",
        "Apply whichever skills are relevant to the user's request.",
        "",
    ]
    for skill in _skills(plugin):
        parts += ["---", "", skill.read_text(encoding="utf-8").strip(), ""]
    commands = _commands(plugin)
    if commands:
        parts += ["---", "", "## Available Workflows", "",
                  "The following workflows chain several skills together. "
                  "Run one when the user asks for it by name.", ""]
        for cmd in commands:
            fields, body = _split(cmd)
            steps = body.split("## Steps", 1)[1].strip() if "## Steps" in body else body
            parts += [f"### /{plugin}:{cmd.stem}", "", fields.get("description", ""), "",
                      "#### Steps", "", steps.replace("\n## Output", "\n\n#### Output"), ""]
    return "\n".join(parts).rstrip() + "\n"


def _demote(body: str) -> str:
    """Push a skill's headings down two levels so it nests under the file's own."""
    return re.sub(r"^(#{1,4}) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", body, flags=re.M)


def _paste_sections(manifest: dict) -> tuple[list[str], list[str]]:
    """Return (skill sections, workflow sections) for one plugin."""
    plugin = manifest["name"]
    skills, flows = [], []
    for skill in _skills(plugin):
        fields, body = _split(skill)
        skills += [f"**When to use `{fields['name']}`:** {fields['description']}", "",
                   _demote(body), "", "---", ""]
    for cmd in _commands(plugin):
        fields, body = _split(cmd)
        steps = body.split("## Steps", 1)[1].strip() if "## Steps" in body else body
        steps = steps.replace("\n## Output", "\n\n**What the designer gets**\n")
        flows += [f"### {cmd.stem}", "", fields.get("description", ""), "",
                  f"Start it when the designer says \"{cmd.stem}\" or describes this situation.",
                  "", steps, "", "---", ""]
    return skills, flows


def _paste_file(title: str, blurb: str, manifests: list[dict]) -> str:
    skills, flows, names = [], [], []
    for manifest in manifests:
        s, f = _paste_sections(manifest)
        skills += s
        flows += f
        names += [cmd.stem for cmd in _commands(manifest["name"])]
    start = " or ".join(f'"{n}"' for n in names)
    parts = [
        f"# {title}",
        "",
        "How to use this file: open a new chat with your AI, paste in everything on this page "
        f"or attach the file, and then type {start}.",
        "",
        "Built from Design Career Skills by MC Dean, "
        "https://github.com/Owl-Listener/design-career-skills. MIT licence.",
        "",
        "---",
        "",
        "You are helping a designer who is between jobs. This file covers: " + blurb,
        "",
        HOUSE_RULES,
        "",
        "A skill named with another collection in brackets, such as `portfolio-critique` "
        "(job-search), lives in a different file of this kit. If it is not on this page, "
        "say so and carry on without it.",
        "",
        "## Workflows",
        "",
        "Each workflow is a sequence of steps. Each step names the skill that guides it.",
        "",
        *flows,
        "## Skills",
        "",
        *skills,
        "## To begin",
        "",
        f"Greet the designer in one line, list the workflows on this page ({', '.join(names)}) "
        "with a few words on each, and ask which they want. Then start it.",
    ]
    return "\n".join(parts).rstrip() + "\n"


def build() -> dict[Path, str]:
    out: dict[Path, str] = {}
    manifests = _plugins()
    for manifest in manifests:
        plugin = manifest["name"]
        ext = GEMINI / plugin
        out[ext / "gemini-extension.json"] = json.dumps(
            {"name": plugin, "version": manifest["version"],
             "description": manifest["description"], "contextFileName": "GEMINI.md"},
            indent=2) + "\n"
        out[ext / "GEMINI.md"] = _gemini_context(manifest)
        out[ANY_AI / f"{plugin}.md"] = _paste_file(
            f"{_title(plugin)}, for any AI chat", manifest["description"], [manifest])
    out[ANY_AI / "everything.md"] = _paste_file(
        "Design Career Skills, for any AI chat",
        "showing past work, running the search week by week, "
        "preparing for interviews, and moving toward AI product design.",
        manifests)
    return out


def main() -> None:
    check = "--check" in sys.argv
    stale = []
    files = build()
    for path, content in files.items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == content:
            continue
        stale.append(path.relative_to(ROOT))
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
    if check and stale:
        print("Out of date: " + ", ".join(str(p) for p in stale))
        print("Run 'python3 scripts/build-runtimes.py' and commit the result.")
        sys.exit(1)
    print(f"{'Checked' if check else 'Built'} {len(files)} files"
          + (f", {len(stale)} changed." if stale and not check else "."))


if __name__ == "__main__":
    main()
