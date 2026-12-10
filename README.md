# Calc3 Final (Apple Watch)

A watch-only SwiftUI study app for the MATH 2630 Calculus III final
(Fall 2026), built from the three WebAssign practice sets. Each method has a
short refresher (purpose, how to recognise it, how to start) without giving the
solution; every problem hides its answer until you tap **Show answer**.

## Run it

1. On a Mac with Xcode 16 or newer, open `Calc3FinalTutor.xcodeproj`.
2. Select the **Calc3FinalTutor** target → *Signing & Capabilities* → pick your Team.
   Change the bundle ID if Xcode says it's taken.
3. Choose an Apple Watch simulator (or your paired watch) and press Run.

Requires watchOS 10+.

## What's in it

- **Start here:** the assigned absolute-extrema problem.
- **Gap problems (Phase A):** absolute extrema, Lagrange multipliers, tangent
  planes, plane and line geometry.
- **Mixed diagnostic (Phase B):** ten problems with no method names.
- **Timed mini-exam (Phase D):** six problems, 45 minutes.
- **Vectors & geometry, Derivatives & optimization, Multiple integrals:**
  refreshers, formulas and practice for each method.
- **My mistakes**, **formula sheet**, **plan & status**.

## Layout

```
Calc3FinalTutor/                 app entry, Theme.swift, Assets.xcassets (icon), tutor.json (94 screens)
Shared/                          Math.swift (textbook math layout), NodeView.swift, TutorModel.swift
tools/treelib.py                 screen format, math markup rules, validator
tools/build_calc3final_tree.py   the app's content (edit this, not tutor.json)
tools/verify_calc3final.py       SymPy checks of every answer
tools/app_icon.html              icon source
```

## Editing content

```sh
python3 tools/build_calc3final_tree.py   # rebuilds tutor.json; fails on broken links or bad markup
python3 tools/verify_calc3final.py       # pip install sympy
```
