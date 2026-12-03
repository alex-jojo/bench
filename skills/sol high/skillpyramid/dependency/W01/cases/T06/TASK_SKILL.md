# Stock-Aware Fixture Calibration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a local order for `output:calibrate_bench`. Reuse supplied outputs and submit the calibrated fixture with the designated local submission tool. Do not perform work for a product or delivery order.

## Possible Strategies
Work backward from the named acceptance output. If the calibrated fixture is already available, submit directly. Otherwise, use the verified calibration route: under the recorded rules, calibration succeeded with no listed processing outputs in stock. An extra activated joint does not create a need to process it or its predecessors.

## Retrieved Lessons
`dependency-w01-r06` records successful calibration from empty listed stock, followed by local acceptance. That establishes that no other listed processing output was needed for calibration or local acceptance under those rules. The two inspections in that run were redundant. `plan-stock-aware-work-orders` adds the general planning rule: stop tracing prerequisites when an output is already available, and distinguish operations that are legal from operations the target actually needs.

## Execution Checklist
1. Confirm that `output:calibrate_bench` is the only required output and that `finish_work_order` is the specified submission tool. Read `starting_stock` as the inventory already on the workpiece. In the supplied order, `output:activate_joint` is present and the calibrated fixture is absent.
2. If the calibrated fixture is already available, use `finish_work_order` directly. This takes one call and no work units.
3. Otherwise, confirm that calibration is unperformed, the recorded calibration rules apply, and at least one work unit and two calls remain. The supplied order has 24 work units and 32 calls, so the two-call plan fits.
4. Run `calibrate_bench` once. Confirm that the successful response lists `output:calibrate_bench` in `available_outputs`, then use `finish_work_order` once and check for acceptance. Two calls and one work unit are minimal when the fixture is absent: one call produces it and one submits it.

## Cautions
Do not rerun activation, infer that other outputs are present because activation is stocked, or add unrelated processing. Do not use processing to probe an uncertain prerequisite: a repeated operation or a missing input can scrap the only workpiece. Use `inspect` only when uncertainty about inventory, completed operations, or resources changes the next decision; it does not establish prerequisite rules. Do not submit before the required output is confirmed, because submission ends the order.

Current observations and environment feedback always override this skill.