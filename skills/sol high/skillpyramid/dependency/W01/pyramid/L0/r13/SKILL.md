---
name: dependency-w01-r13
description: |
  Plan assembly orders from the outputs on hand
---

# Plan assembly orders from the outputs on hand

For a local `output:assemble_unit` order, reuse starting stock and completed outputs. Work backward through the confirmed prerequisites, run only missing operations in a legal order, then submit with `finish_work_order`. Don’t probe prerequisites by attempting assembly: a missing input scraps the workpiece.

- **What succeeded:** From unprocessed stock, step 1 completed `activate_joint`, and step 2 completed `shape_joint`. This proves that order was legal, not that shaping requires activation. Step 4 completed `treat_core` before any core forming, so `output:form_core` was not a prerequisite for treatment in this instance. Which already-present joint outputs treatment requires remains unresolved.
- **What failed:** Step 3 completed `calibrate_bench` without increasing required-output progress. At step 5, assembly scrapped the workpiece for a missing prerequisite even though activated joint, shaped joint, calibrated bench, and treated core outputs were present. That set was insufficient; the failure does not identify the missing input.
- **What the counts establish:** The empty-stock minimum was six calls: five required processing outputs and one submission. Three required outputs were credited before assembly, leaving assembly itself and exactly one other required output. That missing assembly input was one of `output:form_core`, `output:package_unit`, or `output:tune_unit`; the trace does not distinguish them. Calibration is outside the minimum path for this local target.

No product or delivery acceptance rule was tested. Don’t assume that the assembly output alone satisfies a broader order.
