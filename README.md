# Calc3 Final (Apple Watch)

A watch-only SwiftUI study app for the MATH 2630 Calculus III final
(Fall 2026). For each problem type: the formulas, when to use it, the steps,
the usual pitfall, and one worked example.

## Run it

1. On a Mac with Xcode 16 or newer, open `Calc3FinalTutor.xcodeproj`.
2. Select the **Calc3FinalTutor** target → *Signing & Capabilities* → pick your Team.
   Change the bundle ID if Xcode says it's taken.
3. Choose an Apple Watch simulator (or your paired watch) and press Run.

Requires watchOS 10+.

## What's in it

- **Vectors & geometry:** dot and cross products, lines, planes, line meets
  plane, two lines, tangent line, unit tangent, arc length, curve of intersection.
- **Derivatives & optimization:** absolute extrema, Lagrange multipliers,
  critical points, tangent planes (graph and level surface), gradient and
  directional derivative, chain rule.
- **Multiple integrals:** reversing the order, polar, surface area,
  cylindrical, spherical.

## Layout

```
Calc3FinalTutor/                 app entry, Theme.swift, Assets.xcassets (icon), tutor.json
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
