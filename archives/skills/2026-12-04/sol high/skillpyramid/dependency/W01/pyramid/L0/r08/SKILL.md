---
name: dependency-w01-r08
description: |
  Work-order planning: reuse stock and separate legality from necessity
---

## Work-order planning: reuse stock and separate legality from necessity

Start with `starting_stock` and track the outputs reported after each successful call. Work backward from the target: a local order needs its named output, while a product or delivery order needs every output in its acceptance rule. Run only missing, prerequisite-ready operations, then use the specified submission tool. Skip inspection when the state is already known. Never probe a suspected dependency by processing: a missing prerequisite or a repeated operation scraps the workpiece.

**Verified delivery plan.** With `form_core`, `treat_core`, and `activate_joint` supplied, steps 1–6 succeeded in this order: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`. Delivery was accepted in the recorded minimum of six calls and five work units. None of the five new outputs could be omitted from a successful plan with that stock, but the run does not show which were checked directly at delivery and which were needed as processing prerequisites.

**Dependency limits.** Step 1 establishes that shaping was legal with only the three stocked outputs. Step 2 establishes that assembly was legal with those outputs plus the shaped joint, before calibration, tuning, or packaging. Thus calibration before assembly is ruled out as a requirement; calibration *before* assembly as a legal alternative remains untested. Shaping before assembly and tuning before packaging show legal orderings, not proven dependencies: the earlier output could be a prerequisite or be needed separately. No prerequisites for producing the three supplied outputs were tested.
