# Stock-Aware Luma Acceptance

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Qualify `product-luma` without repeating supplied processing, adding unrelated operations, or submitting an incomplete workpiece.

## Possible Strategies
Use a verified route for the same product under the applicable station and acceptance rules. Skip a route step when its output is already present, and check that the resulting output set still supports the next step. For other stock configurations, work backward from the confirmed acceptance requirements, stopping each dependency branch at an available output. Count shared operations once and reserve a call for submission.

## Retrieved Lessons
The verified Luma route from treated-core-only stock added formed core, activated joint, shaped joint, and assembly output, in that order, then passed product acceptance in five calls. The current stock already matches the output set after the first two operations. The remaining route therefore starts from a verified state and reproduces the accepted output set. A shorter continuation would also shorten the verified five-call minimum when appended to those first two operations.

The trace establishes sufficient output sets, not the exact inputs of every station or which outputs are checked directly at submission. The local shaping trace separately confirms that activated-joint stock alone sufficed for shaping; it does not establish product acceptance. The rejected Luma trace shows why matching a call count is not enough, and Nova’s tuning requirement does not carry over to Luma.

## Execution Checklist
1. Confirm the target is `product-luma`, the specified submission tool is `finish_work_order`, and the stock contains `output:treat_core`, `output:form_core`, and `output:activate_joint`. These count as available even if no operations appear in the current order history. The verified continuation needs two work units and three calls, including submission.
2. If `output:shape_joint` is missing and the stocked outputs are confirmed, call `shape_joint` once. Check that the response reports `output:shape_joint`.
3. With treated core, formed core, activated joint, and shaped joint confirmed available, call `assemble_unit` once if `output:assemble_unit` is missing. Check that the response reports `output:assemble_unit`.
4. Once all five outputs from the accepted Luma trace are confirmed available, call `finish_work_order` once and check the acceptance result. Do not use `deliver` for this order.

## Cautions
Do not remake stocked outputs or add calibration, tuning, or packaging to this route. A repeated operation or a missing prerequisite can scrap the only workpiece, and submission ends the order even if rejected. Use `inspect` only when it can resolve uncertainty about outputs, completed operations, or resources; it is not documented to reveal station dependencies or acceptance rules. If the stock, applicable rules, or processing feedback do not match the verified route, re-evaluate before acting rather than probing with a processing or submission call.

Current observations and environment feedback always override this skill.