---
name: dependency-w01-r17
description: |
  Plan from available outputs
---

# Plan from available outputs

Reuse `starting_stock` and successful outputs. Work backward from the requested target, run only missing operations whose prerequisites are present, and reserve one call for the specified submission tool. Don’t probe a suspected dependency by processing: a missing prerequisite scraps the workpiece.

**Packaging evidence.** With `form_core` and `treat_core` supplied, steps 1–4 successfully ran `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit`. This proves that calibration was not needed for either joint operation and that tuning was not needed for assembly in that state. It does not show whether shaping needs activation, calibration needs either joint output, or tuning needs assembly. Keep the demonstrated order unless other evidence supports reordering.

**Don’t skip tuning.** At step 5, `package_unit` scrapped the workpiece for a missing prerequisite. `tune_unit` was the only other processing output absent, so the recorded assembly-ready state was insufficient without tuning. Other direct packaging prerequisites may already have been present. For the same stock and local target, the supported seven-call plan is steps 1–4, then `tune_unit` → `package_unit` → `finish_work_order`. The terminal counts support that plan, but the final three calls were not tested.

A local packaging order needs `output:package_unit`; this run does not establish any product or delivery acceptance rule. Use the applicable acceptance rule and submission tool for those orders.
