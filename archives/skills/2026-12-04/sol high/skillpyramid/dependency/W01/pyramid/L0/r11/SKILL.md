---
name: dependency-w01-r11
description: |
  Plan from supplied outputs, not station names
---

# Plan from supplied outputs, not station names

For a local order, work backward from the named output and stop once it is available. For a product or delivery order, use its full acceptance rule instead. Count starting stock and completed outputs as available; run only missing operations whose prerequisites are all present, then use the specified submission tool. Do not probe prerequisites by attempting processing: a missing input or repeated operation scraps the workpiece.

**Formed-core order with an activated joint supplied.** Calibration succeeded at step 1, inspection at step 2 confirmed that the activated joint was present and only calibration had run on this order, and shaping succeeded at step 3. At step 4, `form_core` scrapped the workpiece for a missing prerequisite. Thus the activated joint, calibrated bench, and shaped joint were **not sufficient**, even though calibration and shaping were individually legal.

The reported minimum of **three calls** and **two new required outputs** imply that, from this stock, an optimal route makes one still-unidentified prerequisite output, runs `form_core`, and submits with `finish_work_order`. Neither calibration nor shaping belongs in that route. The evidence does not identify which of `treat_core`, `assemble_unit`, `tune_unit`, or `package_unit` produces the missing input, or whether `form_core` also requires the supplied activated joint.

The observed calibration-then-shaping order does not prove that shaping requires calibration or that reversing them is legal. No product or delivery acceptance rule was tested.
