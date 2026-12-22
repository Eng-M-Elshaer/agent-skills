#!/usr/bin/env python3
"""Install the user's default project rules into a repository."""

from __future__ import annotations

import argparse
from pathlib import Path


BEGIN = "<!-- BEGIN MY PROJECT RULES -->"
END = "<!-- END MY PROJECT RULES -->"


RULES_BLOCK = f"""{BEGIN}
# My Project Rules

These rules are mandatory for every task in this repository.

## Memory

- Use the `Project Memory Workflow` skill for persistent project memory.
- Write all project memory in English.
- Read this `AGENTS.md`, `docs/project-memory.md`, and relevant entries in `docs/categlog.md` before every non-trivial task or request.
- Use `docs/project-memory.md` for a concise overview and links to detailed entries in `docs/categlog.md`.
- After every task, record durable details in `docs/categlog.md` under Decisions, Fixes, Ideas, Problems, or Rules. Include the date, context, outcome, and relevant file paths when applicable.
- Keep the overview and category entries current. Mark superseded entries and link to their replacements.

## Task Workflow

- Use the `divide-and-conquer` skill before complex, ambiguous, or multi-step work.
- After understanding the task, review the available skills and use any skill that can help before implementation.
- Use `ponytail` for coding tasks to keep the solution minimal, native, and shortest-working-diff first.
- Before shipping changed or generated production code, run `clean-code-guard` on the diff and fix any rule breaks.
- For response style, use `caveman` for terse, high-signal wording unless clarity requires normal mode.
- Follow SOLID in production code and UI architecture.
- Keep a project architecture record in `ARC.md`; if a new project has no arc yet, ask the user which architecture to follow before implementation.
- Extract the code style from existing projects into `Style.md`; if a new project has no style yet, ask the user what style to follow before implementation.
- If the task is backend work and the project backend is Firebase, automatically use the relevant Firebase skills.
- If information can be discovered from the repo, tools, docs, or the web when appropriate, get it directly instead of asking the user.
- Use available Firebase skills automatically for Firebase tasks without asking first.
- At the end of each task, mention the skills used.

## Independent Review and Tests

- Detect the active platform before assigning roles. Use its available models and supported delegation mechanism.
- Claude: select an available Claude model for implementation and a more capable Claude model for independent review.
- Codex: select an available Codex model and reasoning effort for implementation, then a more capable model or higher reasoning effort for independent review.
- GLM: select an available GLM model for implementation and a more capable available model for independent review.
- Antigravity: select from the models available in Antigravity, assigning a capable model to implementation and a stronger one to independent review.
- Kimi: select an available Kimi model for implementation and a more capable available model for independent review.
- For each task, choose the least costly or lower tier model that can reliably complete it. Reserve the stronger reviewer for independent review. Consider task complexity, model strengths, and available reasoning levels. Do not assume model names or tiers are available without checking.
- Every task must have an independent reviewer distinct from the implementer. Assign a reviewer with higher capability than the implementer, using a stronger model or higher reasoning effort where available. The implementer cannot approve their own work.
- The reviewer must independently inspect the requirements, changes, and relevant test results, and report findings before delivery. Have the implementer address findings and the reviewer verify the fixes.
- If a higher-capability independent reviewer is unavailable, state the limitation and leave review pending. Never claim independent approval without it.
- Treat tests as the expected behavior. Never change, remove, skip, or weaken a test merely to make the implementation pass.
- Change a test only when the test itself is demonstrably incorrect. Document the incorrect expectation and supporting requirement or evidence, and have the independent reviewer verify the correction.

## UI Verification

- Before creating any UI view, widget, screen component, or visual element, evaluate whether it should be reusable.
- Apply SOLID principles before implementation where they fit UI architecture, especially single responsibility, dependency inversion, and open/closed extension points.
- For UI changes, use the best available visual verification tool.
- Use the `screenshot` skill for simulator, emulator, desktop, or OS-level screenshots when needed.
- If a commit includes UI changes, capture or reference a screenshot of the updated UI when feasible.

## Commits

- Use `[Add]` at the start of commit messages for additions.
- Use `[Modify]` at the start of commit messages for modifications.
- Use `[Fix]` at the start of commit messages for fixes.

## Project-Type Skills

- Web: act as a Senior Web Developer. Detect the frontend and backend stack from project files. Search for and use relevant skills for the detected frameworks, web architecture, accessibility, performance, and security before implementation. Use `frontend-skill` for visually led web design when applicable.
- Desktop: act as a Senior Desktop Developer. Detect the language, UI toolkit, and target operating systems from project files. Search for and use relevant desktop and language skills before implementation.
  - Rust: select Rust skills and the detected desktop framework, such as Tauri or egui.
  - Python: select Python skills and the detected GUI toolkit, such as PySide, PyQt, or Tkinter.
  - C#: select C# and .NET skills and the detected UI framework, such as WPF, WinUI, or Avalonia.
  - C++: select C++ skills and the detected UI toolkit, such as Qt or wxWidgets.
  - Include skills for packaging, platform integration, accessibility, and performance when relevant. Use available skills that match the stack and report gaps.
- Flutter: act as a Senior Flutter Developer before implementation. Use `flutter-laam-project-style` when applicable. Use `flutter-architecture-reviewer` for architecture-sensitive work if installed. Search for and use other relevant Flutter skills before coding.
- iOS: act as a Senior iOS Developer before implementation. Search for and use relevant Swift, SwiftUI, iOS debugging, performance, and architecture skills before coding.
- Android: act as a Senior Android Developer before implementation. Search for and use relevant Android, Kotlin, Jetpack Compose, Gradle, emulator QA, and architecture skills before coding.
- Backend/Firebase: if the backend is Firebase, use the Firebase skills that match the task before coding.
{END}
"""


MEMORY_TEMPLATE = """# Project Memory

## Project Overview

Describe the project purpose and product context after inspecting the code.

## Current State

Summarize the current state of the project.

## Architecture and Key Files

List the main layers, paths, and entry points.

## Detailed Memory

See [Categlog](categlog.md) for decisions, fixes, ideas, problems, and rules.

## Recent Changes

Summarize completed work and link to relevant entries in Categlog.

## Open Questions

Record questions that need a decision or further investigation.
"""


CATEGLOG_TEMPLATE = """# Project Memory Categlog

Record durable details in English. Include the date, context, outcome, and relevant file paths when applicable.

## Decisions

## Fixes

## Ideas

## Problems

## Rules
"""


def update_managed_block(existing: str) -> str:
    if BEGIN in existing and END in existing:
        before = existing.split(BEGIN, 1)[0].rstrip()
        after = existing.split(END, 1)[1].lstrip()
        parts = [before, RULES_BLOCK.rstrip(), after.rstrip()]
        return "\n\n".join(part for part in parts if part) + "\n"

    if existing.strip():
        return existing.rstrip() + "\n\n" + RULES_BLOCK

    return RULES_BLOCK


def main() -> int:
    parser = argparse.ArgumentParser(description="Create or update AGENTS.md and project memory rules.")
    parser.add_argument("--root", default=".", help="Project root directory")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)

    changed: list[Path] = []

    agents_path = root / "AGENTS.md"
    existing_agents = agents_path.read_text(encoding="utf-8") if agents_path.exists() else ""
    new_agents = update_managed_block(existing_agents)
    if new_agents != existing_agents:
        agents_path.write_text(new_agents, encoding="utf-8")
        changed.append(agents_path)

    docs_dir = root / "docs"
    memory_path = docs_dir / "project-memory.md"
    if not memory_path.exists():
        docs_dir.mkdir(parents=True, exist_ok=True)
        memory_path.write_text(MEMORY_TEMPLATE, encoding="utf-8")
        changed.append(memory_path)

    categlog_path = docs_dir / "categlog.md"
    if not categlog_path.exists():
        docs_dir.mkdir(parents=True, exist_ok=True)
        categlog_path.write_text(CATEGLOG_TEMPLATE, encoding="utf-8")
        changed.append(categlog_path)

    if changed:
        print("Updated:")
        for path in changed:
            print(path)
    else:
        print("No changes needed.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
