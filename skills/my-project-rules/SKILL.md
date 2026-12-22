---
name: my-project-rules
description: Create or update repo-local project rules for a new or existing project. Use when setting up a project for the user's default workflow, creating or refreshing AGENTS.md, enforcing persistent project memory, selecting relevant skills automatically by project type, or onboarding Codex into a repository before implementation work.
---

# My Project Rules

Use this skill to install the user's default repo rules into a project. The primary output is a root `AGENTS.md` section, a concise `docs/project-memory.md` overview, and a `docs/categlog.md` file for detailed entries.

## Workflow

1. Confirm the project root.
   - Default to the current working directory.
   - If the user names a path, use that path.
   - Inspect the repo before writing: list top-level files and detect project type from files such as `pubspec.yaml`, `Package.swift`, `*.xcodeproj`, `build.gradle`, `settings.gradle`, `firebase.json`, or `package.json`.

2. Run the setup script from the project root:

```bash
python3 /Users/restart/.codex/skills/my-project-rules/scripts/setup_project_rules.py --root .
```

3. Review the resulting files.
   - `AGENTS.md` must contain the user's default workflow rules.
   - `docs/project-memory.md` and `docs/categlog.md` must exist unless the repo already uses another memory convention.
   - Preserve unrelated existing `AGENTS.md` content.

4. After setup, apply the rules immediately for the rest of the task.

## Installed Rules

The generated `AGENTS.md` tells future agents to:

- Use `Project Memory Workflow` for persistent repo memory.
- Write all project memory in English.
- Read `AGENTS.md`, `docs/project-memory.md`, and relevant entries in `docs/categlog.md` before every non-trivial task.
- Keep a concise overview and links in `docs/project-memory.md`. Record detailed entries in `docs/categlog.md` under Decisions, Fixes, Ideas, Problems, and Rules.
- After every task, update relevant entries with the date, context, outcome, and file paths when applicable. Mark superseded entries and link to replacements.
- Use `divide-and-conquer` before complex or multi-step work.
- After understanding the task, review the available skills and use any skill that can help before implementation.
- Use `ponytail` for coding tasks to keep the solution minimal, native, and shortest-working-diff first.
- Use `clean-code-guard` on changed production code before presenting, committing, or merging it.
- Use `caveman` for terse, high-signal responses unless clarity requires normal mode.
- Follow SOLID in production code and UI architecture.
- Keep a project architecture record in `ARC.md`; if a new project has no arc yet, ask the user which architecture to follow before implementation.
- Extract the code style from existing projects into `Style.md`; if a new project has no style yet, ask the user what style to follow before implementation.
- Choose Firebase skills automatically for Firebase work without asking.
- Gather discoverable information directly instead of asking the user.
- Use `screenshot` for UI changes when a visual check is available.
- Follow commit prefixes: `[Add]`, `[Modify]`, or `[Fix]`.
- Mention the skills used at the end of each task.
- Detect whether the active platform is Claude, Codex, GLM, Antigravity, or Kimi. Check available models and reasoning levels before assigning roles.
- Choose the lowest tier model that can reliably implement the task. Choose a more capable model or reasoning level for independent review.
- For Claude, Codex, GLM, and Kimi, select from the models available on that platform. In Antigravity, select from its available models regardless of provider. Use the platform's supported delegation mechanism.
- At the end of every task, use an independent reviewer distinct from the implementer. Select a reviewer with higher capability, using a stronger model or higher reasoning effort where available. Choose one suited to the project's language and framework.
- The reviewer independently checks requirements, changes, and relevant test results. The implementer addresses findings and the reviewer verifies fixes. If a higher-capability independent reviewer is unavailable, report the limitation and leave review pending.
- Never change, remove, skip, or weaken a test merely to make the implementation pass. Change a test only when its expectation is demonstrably incorrect. Document the evidence and have the independent reviewer verify the correction.
- Act as a senior specialist for the project type before implementation:
  - Web: act as a Senior Web Developer. Detect the frontend and backend stack and use relevant web, accessibility, performance, and security skills. Use `frontend-skill` for visually led design when applicable.
  - Desktop: act as a Senior Desktop Developer. Detect the language, UI toolkit, and target operating systems. Use relevant Rust, Python, C#, or C++ skills and skills for the detected toolkit.
  - iOS: act as a Senior iOS Developer.
  - Android: act as a Senior Android Developer.
  - Flutter: act as a Senior Flutter Developer.
  - Use the most relevant skills for that stack before coding.
  - If the backend is Firebase, use the matching Firebase skills before coding.

## Skill Selection Rules

Apply these when the generated rules are active:

- Coding tasks: use `ponytail` first, then apply `clean-code-guard` before delivery.
- Response style: use `caveman` for concise, high-signal wording unless the user needs clarity in normal mode.
- Architecture: follow SOLID and keep `ARC.md` as the project architecture record. For new projects, ask which architecture/arc to follow before first implementation.
- Style: extract the code style into `Style.md` for existing projects. For new projects, ask which style to follow before first implementation.
- Web: inspect project files for the frontend and backend frameworks. Search available skills for the detected stack, accessibility, performance, and security. Use `frontend-skill` for visually led design when applicable.
- Desktop: inspect project files for the language, UI toolkit, and target operating systems. Search available skills for Rust with Tauri or egui, Python with PySide, PyQt, or Tkinter, C# with WPF, WinUI, or Avalonia, and C++ with Qt or wxWidgets as applicable. Include packaging, platform integration, accessibility, and performance skills when relevant. Report gaps in available skills.
- Flutter: act as a Senior Flutter Developer, then use `flutter-laam-project-style` before implementation when the project follows Flutter, Clean Architecture, BLoC/Cubit, Freezed, Dio, or GetIt patterns. Use `flutter-architecture-reviewer` for architecture review or when structure decisions are involved if that skill is installed.
- iOS: act as a Senior iOS Developer, then search for and use relevant Swift, SwiftUI, iOS debugging, performance, and architecture skills before implementation.
- Android: act as a Senior Android Developer, then search for and use relevant Android, Kotlin, Jetpack Compose, Gradle, emulator QA, and architecture skills before implementation.
- Backend/Firebase: if the backend is Firebase, search for and use the matching Firebase skills before implementation.
- Firebase: use available Firebase skills automatically for authentication, Firestore, hosting, app hosting, Data Connect, AI Logic, and other Firebase tasks.
- UI changes: use the most specific visual verification tool available; use `screenshot` when OS-level or simulator screenshots are needed.
- UI components: before creating any UI view, widget, screen component, or visual element, evaluate whether it should be reusable and design it with SOLID principles where they apply.
- Model workflow: assess task complexity and available model strengths on the active platform. Use the least costly capable implementer and a separate, higher-capability reviewer suited to the project's language and framework. Report when independent review is unavailable.

## Script Behavior

`scripts/setup_project_rules.py`:

- Creates `AGENTS.md` if missing.
- Updates only the managed `My Project Rules` block if `AGENTS.md` already exists.
- Creates `docs/project-memory.md` and `docs/categlog.md` with English sections if missing.
- Does not overwrite existing project memory or Categlog.
- Prints the changed file paths.
