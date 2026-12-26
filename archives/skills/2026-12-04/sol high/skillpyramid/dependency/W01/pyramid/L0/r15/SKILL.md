---
name: dependency-w01-r15
description: |
  Provisional skill: Plan a local tuning order
---

# Provisional skill: Plan a local tuning order

- **Reuse stock and completed outputs.** Work backward from the requested output and run only missing prerequisites. Never repeat an operation or try one with an unresolved prerequisite: either mistake can scrap the workpiece. Submit a local tuning order with `finish_work_order` once `output:tune_unit` is available.
- **Use the demonstrated prefix for blank stock.** Steps 1–5 succeeded in this order: `treat_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `form_core`. This is a legal sequence, not a proven dependency chain. Treatment worked without forming, and activation worked without shaping. Whether activation can run without treatment, or which other steps can be reordered, was not tested.
- **Resolve the missing tuning prerequisite before proceeding.** Step 6, `tune_unit`, scrapped the workpiece for a missing prerequisite despite 19 work units remaining before the call. The terminal report credited five of seven required new outputs and recorded an eight-call minimum including submission. Besides tuning itself, exactly one of `output:assemble_unit` and `output:package_unit` is therefore required for this blank-stock tuning order. The trace rules out tuning directly after the five-step prefix and rules out needing both stations for this local target, but does not identify which one is needed. Do not guess or run both as a hedge.

No product or delivery acceptance rule was tested.
