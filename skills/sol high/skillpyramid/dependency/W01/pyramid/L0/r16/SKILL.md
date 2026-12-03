---
name: dependency-w01-r16
description: |
  Work-order skill: reuse stock and verify prerequisites
---

# Work-order skill: reuse stock and verify prerequisites

Start from `starting_stock`. Work backward from the local target or from every output in the product or delivery acceptance rule. Run only missing operations, once each, with all inputs present. Reorder independent operations as needed, skip redundant inspections, and use the specified submission tool once the target is met. Do not probe prerequisites by attempting processing: a missing input scraps the workpiece.

**What the tuning run establishes.** With formed and treated core already supplied, steps 1–3 (`activate_joint`, `shape_joint`, `assemble_unit`) each succeeded and added a required output. That prefix was legal; it does not prove that each station directly requires the preceding station’s output. At step 4, `tune_unit` scrapped the workpiece for a missing prerequisite despite 21 work units remaining. The five outputs then present were insufficient for tuning.

**What remains unresolved.** The terminal diagnostic reports five new required outputs and a six-call minimum including submission. Beyond the three successful operations, that leaves tuning and exactly one of `calibrate_bench` or `package_unit`. The run rules out needing neither or both for this local order, but neither candidate was tried, so it does not identify which one tuning lacked. Resolve that dependency before acting rather than guessing. The run did not reach `finish_work_order` and does not establish any product or delivery acceptance set.
