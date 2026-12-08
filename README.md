# Exam tutors for Apple Watch

Three watch-only SwiftUI apps built on the same code. Pick a problem type and
the app shows every equation for it, written as textbook math (stacked
fractions, integral limits, matrices), with a short process and the mistake to
avoid.

| App | Course | Project |
|---|---|---|
| **Calc3 Tutor** | MATH 2630 Exam 3 (multiple integrals, vector calculus) | `Calc3Tutor.xcodeproj` |
| **DiffEq Tutor** | MATH 2650 Exam 3 (undetermined coefficients, systems, eigenvalues) | `DiffEqTutor.xcodeproj` |
| **Final Tutor** | MATH 2650 cumulative final (Exams 1–3) | `FinalTutor.xcodeproj` |

## Run it

1. On a Mac with Xcode 16 or newer, open the app's `.xcodeproj`.
2. Select the target → *Signing & Capabilities* → pick your Team.
   Change the bundle ID if Xcode says it's taken.
3. Choose an Apple Watch simulator (or your paired watch) and press Run.

Requires watchOS 10+.

## Layout

```
Shared/            code both apps use: Math.swift (math layout), NodeView.swift, TutorModel.swift
Calc3Tutor/        app entry, Theme.swift (topic colours), tutor.json (41 screens)
DiffEqTutor/       app entry, Theme.swift, tutor.json (61 screens)
FinalTutor/        app entry, Theme.swift, tutor.json (146 screens)
tools/treelib.py   screen format + math markup rules + validator
tools/build_tree.py, build_diffeq_tree.py, build_final_tree.py   content for each app
tools/verify_examples.py, verify_diffeq.py, verify_final.py      SymPy checks of every answer
```

## DiffEq Tutor

- **Problem types:** Modules A–G (complementary solutions, undetermined
  coefficients with the (m, r, k) triple and duplication index s, first-order
  conversion, elimination, distinct real, complex and repeated/defective
  eigenvalues).
- **My mistakes:** the eight recurring mistakes, each with how to catch it;
  the same warnings appear on the screens where they happen.
- **Study plan:** the recommended sequence. Each step is a new problem; the
  answer stays hidden until you tap **Show answer**. No hints.
- **Simulated exam:** ten new problems in the review's order. Self-check
  only; it is not the professor's rubric.
- **Official review Q1–10:** each review question linked to its method.

## Final Tutor

- **Identify the method:** 12 unlabeled equations; tap to see the method and why.
- **Methods by area:** first-order, higher-order linear, qualitative and
  numerical, systems, applications. Each has the formulas, steps and the
  mistake to watch.
- **Previous exam problems:** Exams 1–3, Q1–4 each, with answers hidden
  until you tap. Reconstructed from earlier reviews.
- **Retest problems:** seven new problems for the topics flagged for
  retention checks.
- **Mixed final practice:** ten problems with no method names; self-graded.
- **My mistakes** (all 17), **exam-day checklist**, **formulas**, and
  **plan & status**.

## Editing content

Don't edit `tutor.json` by hand. Edit the builder, then:

```sh
python3 tools/build_tree.py          # Calc3Tutor/tutor.json
python3 tools/build_diffeq_tree.py   # DiffEqTutor/tutor.json
python3 tools/build_final_tree.py    # FinalTutor/tutor.json
python3 tools/verify_examples.py     # SymPy checks (pip install sympy)
python3 tools/verify_diffeq.py
python3 tools/verify_final.py
```

The builders fail on broken links, unreachable screens or bad math markup.

## Reusable template

`menu-app-template/` generalizes this structure to any subject, OS and
device: one `tree.json` data file, a spec, a validator, and web, terminal and
SwiftUI renderers. Start with `menu-app-template/CLAUDE.md`.
