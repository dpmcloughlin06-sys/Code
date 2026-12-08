# Final Tutor (Apple Watch)

A watch-only SwiftUI study app for MATH 2650 cumulative final (Exams 1–3). Pick a problem type and the
app shows every equation for it as textbook math (stacked fractions, integral
limits, matrices), with a short process and the mistake to avoid.

## Run it

1. On a Mac with Xcode 16 or newer, open `FinalTutor.xcodeproj`.
2. Select the **FinalTutor** target → *Signing & Capabilities* → pick your Team.
   Change the bundle ID if Xcode says it's taken.
3. Choose an Apple Watch simulator (or your paired watch) and press Run.

Requires watchOS 10+.

## What's in it

- **Identify the method:** 12 unlabeled equations; tap for the method and why.
- **Methods by area:** first-order, higher-order linear, qualitative and
  numerical, systems, applications.
- **Previous exam problems:** Exams 1–3, Q1–4 each, answers hidden until you tap.
- **Retest problems:** seven new problems for the flagged weak areas.
- **Mixed final practice:** ten problems with no method names (self-graded).
- **My mistakes** (17), **exam-day checklist**, **formulas**, **plan & status**.

## Layout

```
FinalTutor/          app entry, Theme.swift (colours), Assets.xcassets (icon), tutor.json (146 screens)
Shared/         Math.swift (textbook math layout), NodeView.swift, TutorModel.swift
tools/treelib.py               screen format, math markup rules, validator
tools/build_final_tree.py      the app's content (edit this, not tutor.json)
tools/verify_final.py          SymPy checks of every answer
tools/app_icon.html            icon source
```

## Editing content

```sh
python3 tools/build_final_tree.py   # rebuilds FinalTutor/tutor.json; fails on broken links or bad math markup
python3 tools/verify_final.py    # pip install sympy
```

CI (`.github/workflows/build.yml`) builds the app for the watch simulator and a
real watch, checks the icon, runs the SymPy checks and screenshots a few screens.
