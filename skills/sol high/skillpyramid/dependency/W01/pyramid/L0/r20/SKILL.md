---
name: dependency-w01-r20
description: |
  Provisional skill: Plan from available outputs
---

# Provisional skill: Plan from available outputs

Count `starting_stock` as already available. For a local order, target only the named output and its missing prerequisites. For a product or delivery order, cover the full acceptance rule and its missing prerequisites. Run each needed operation once, in a legal order, then use the specified submission tool. Skip inspection when stock and processing feedback already establish the state. Don’t probe uncertain dependencies: a missing-input attempt can scrap the workpiece, and submission ends the order even if rejected.

**Supported delivery plan with `output:activate_joint` already stocked:** Steps 1–6 successfully ran `treat_core` → `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit`. Step 7 used the correct tool, `deliver`, but was rejected without scrapping the workpiece. The terminal report counted six of seven new required outputs; `output:package_unit` was the only missing one. Keep the successful prefix, add `package_unit`, then `deliver`. This is the inferred eight-call plan, matching the reported minimum; packaging and successful delivery were not observed.

**Dependency limits:** Step 1 succeeded with only the activated joint output stocked, ruling out a direct `form_core` prerequisite for `treat_core`; it does not show whether activation is required. Step 4 succeeded before calibration, and step 6 before packaging, ruling out those respective prerequisites. The observed order does not prove that treatment is required for forming, assembly for calibration, or calibration for tuning. Activation from unstocked conditions, packaging’s exact inputs, and which outputs are checked directly at delivery versus needed as prerequisites remain unresolved.
