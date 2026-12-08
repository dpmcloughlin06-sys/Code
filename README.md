# Calc3 Tutor (Apple Watch)

A watch-only SwiftUI study app for MATH 2630 Exam 3 (multiple integrals, vector calculus). Pick a problem type and the
app shows every equation for it as textbook math (stacked fractions, integral
limits, matrices), with a short process and the mistake to avoid.

## Run it

1. On a Mac with Xcode 16 or newer, open `Calc3Tutor.xcodeproj`.
2. Select the **Calc3Tutor** target → *Signing & Capabilities* → pick your Team.
   Change the bundle ID if Xcode says it's taken.
3. Choose an Apple Watch simulator (or your paired watch) and press Run.

Requires watchOS 10+.

## What's in it

- Opens on **Problem type** (15 types), then **Tricks & rules** and a
  **Practice exam Q1–40** map.
- Each type screen: equations as textbook math, a short process, the one
  mistake to avoid, and submenus (bounds tables, conversions, examples).

## Layout

```
Calc3Tutor/          app entry, Theme.swift (colours), Assets.xcassets (icon), tutor.json (41 screens)
Shared/         Math.swift (textbook math layout), NodeView.swift, TutorModel.swift
tools/treelib.py               screen format, math markup rules, validator
tools/build_tree.py            the app's content (edit this, not tutor.json)
tools/verify_examples.py       SymPy checks of every answer
tools/app_icon.html            icon source
```

## Editing content

```sh
python3 tools/build_tree.py   # rebuilds Calc3Tutor/tutor.json; fails on broken links or bad math markup
python3 tools/verify_examples.py    # pip install sympy
```

CI (`.github/workflows/build.yml`) builds the app for the watch simulator and a
real watch, checks the icon, runs the SymPy checks and screenshots a few screens.
