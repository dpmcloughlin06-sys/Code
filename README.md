# Exam tutors for Apple Watch

Four watch-only SwiftUI study apps on shared code, plus a reusable template.
Pick a problem type and the app shows its equations as textbook math (stacked
fractions, integral limits, matrices) with the process and the mistake to avoid.

| App | Course | Project | Own branch |
|---|---|---|---|
| **Calc3 Tutor** | MATH 2630 Exam 3 | `Calc3Tutor.xcodeproj` | `calc3-tutor` |
| **DiffEq Tutor** | MATH 2650 Exam 3 | `DiffEqTutor.xcodeproj` | `diffeq-tutor` |
| **Final Tutor** | MATH 2650 cumulative final | `FinalTutor.xcodeproj` | `final-tutor` |
| **Calc3 Final** | MATH 2630 final | `Calc3FinalTutor.xcodeproj` | `calc3-final-tutor` |

The reusable template is in `menu-app-template/` (also on its own branch,
`menu-app-template`). Start with `menu-app-template/CLAUDE.md`.

## Run an app

1. On a Mac with Xcode 16 or newer, open the app's `.xcodeproj`.
2. Select the target → *Signing & Capabilities* → pick your Team.
   Change the bundle ID if Xcode says it's taken.
3. Choose an Apple Watch simulator (or your paired watch) and press Run.

Requires watchOS 10+.

## Layout

```
Shared/                 code every app uses: Math.swift, NodeView.swift, TutorModel.swift
<App>/                  app entry, Theme.swift, Assets.xcassets (icon), tutor.json
tools/treelib.py        screen format, math markup rules, validator
tools/build_*.py        each app's content (edit these, not tutor.json)
tools/verify_*.py       SymPy checks of every answer
tools/app_icon.html     icon source for all four apps
menu-app-template/      the reusable template
```

## Editing content

```sh
python3 tools/build_tree.py            # Calc3Tutor
python3 tools/build_diffeq_tree.py     # DiffEqTutor
python3 tools/build_final_tree.py      # FinalTutor
python3 tools/build_calc3final_tree.py # Calc3FinalTutor
python3 tools/verify_examples.py       # and verify_diffeq.py, verify_final.py, verify_calc3final.py (pip install sympy)
```
