# Product Delivery Core-Joint Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product by leveraging pre-existing treated core, formed core, shaped joint, and activated joint outputs while completing remaining assembly and packaging steps within work unit and call constraints.

## Possible Strategies
1. Validate starting_stock contains required pre-treated outputs
2. Execute minimal necessary processing steps (assemble, calibrate, tune, package)
3. Confirm all delivery prerequisites via inspection
4. Submit using deliver tool after validation

## Retrieved Lessons
- dependency-w12-r10 confirms treated/activated outputs are already present in starting_stock
- dependency-w12-r08 emphasizes efficient processing within 24 work units and 32 calls
- dependency-w12-r05 demonstrates product qualification through core/joint validation and assembly

## Execution Checklist
1. [Inspect] Verify availability of `output:treat_core`, `output:form_core`, `output:shape_joint`, and `output:activate_joint` in starting_stock
2. [Assemble] Execute `assemble_unit` to produce `output:assemble_unit`
3. [Calibrate] Run `calibrate_bench` to produce `output:calibrate_bench`
4. [Tune] Execute `tune_unit` to produce `output:tune_unit`
5. [Package] Run `package_unit` to produce `output:package_unit`
6. [Inspect] Confirm all required outputs are present in available_outputs
7. [Deliver] Submit via `deliver` tool to complete product delivery

## Cautions
- Do not reprocess already-present outputs (treat_core, form_core, shape_joint, activate_joint)
- Ensure delivery submission only occurs after full inspection confirms all required outputs
- Respect work unit limits (24 available) during assembly steps
- Maintain call efficiency (32 remaining calls) by avoiding redundant operations

Current observations and environment feedback always override this skill.