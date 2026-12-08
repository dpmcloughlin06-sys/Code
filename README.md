# DiffEq Tutor (Apple Watch)

A watch-only SwiftUI study app for MATH 2650 Exam 3 (undetermined coefficients, systems, eigenvalues). Pick a problem type and the
app shows every equation for it as textbook math (stacked fractions, integral
limits, matrices), with a short process and the mistake to avoid.

## Run it

1. On a Mac with Xcode 16 or newer, open `DiffEqTutor.xcodeproj`.
2. Select the **DiffEqTutor** target → *Signing & Capabilities* → pick your Team.
   Change the bundle ID if Xcode says it's taken.
3. Choose an Apple Watch simulator (or your paired watch) and press Run.

Requires watchOS 10+.

## What's in it

- **Problem types:** Modules A–G (complementary solutions, undetermined
  coefficients with the (m, r, k) triple and duplication index s, first-order
  conversion, elimination, distinct real, complex and repeated/defective
  eigenvalues).
- **My mistakes:** the eight recurring mistakes, each with how to catch it.
- **Study plan:** the recommended sequence; each step is a problem whose
  answer stays hidden until you tap **Show answer**.
- **Simulated exam:** ten new problems in the review's order (self-check).
- **Official review Q1–10:** each linked to its method.

## Layout

```
DiffEqTutor/          app entry, Theme.swift (colours), Assets.xcassets (icon), tutor.json (61 screens)
Shared/         Math.swift (textbook math layout), NodeView.swift, TutorModel.swift
tools/treelib.py               screen format, math markup rules, validator
tools/build_diffeq_tree.py     the app's content (edit this, not tutor.json)
tools/verify_diffeq.py         SymPy checks of every answer
tools/app_icon.html            icon source
```

## Editing content

```sh
python3 tools/build_diffeq_tree.py   # rebuilds DiffEqTutor/tutor.json; fails on broken links or bad math markup
python3 tools/verify_diffeq.py    # pip install sympy
```

CI (`.github/workflows/build.yml`) builds the app for the watch simulator and a
real watch, checks the icon, runs the SymPy checks and screenshots a few screens.
