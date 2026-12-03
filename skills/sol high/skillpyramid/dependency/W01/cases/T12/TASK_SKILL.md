# Plan Luma from Supplied Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce one qualified `product-luma` without repeating stocked processing, risking the only workpiece, or spending calls on unnecessary inspection.

## Possible Strategies
Work backward from the product acceptance rule when it is explicit. Count supplied and successfully produced outputs as available, stop tracing at stocked outputs, and count shared prerequisites only once. If the full rule is not listed, use a verified route for the same product and applicable station rules as evidence of a sufficient output set. Skip steps whose outputs are already supplied; preserve the proven order of the remaining steps.

## Retrieved Lessons
- The verified treated-core Luma route formed the core, activated the joint, shaped the joint, assembled the unit, and then submitted. It was minimum-call and qualified without calibration, tuning, or packaging.
- Activated joint stock alone was sufficient for shaping in the local shaping trace. The successful Luma route establishes that formed core, treated core, activated joint, and shaped joint together were sufficient for assembly. These are sufficient states, not complete lists of mandatory inputs.
- Under the same fixed rules, stocking formed core and activated joint removes the first two processing calls from the verified Luma route. Shaping and assembly were necessary in that minimum route and occurred after forming and activation, so neither was needed merely to produce an output now stocked. The extra calibrated fixture does not replace either output under the fixed rules.

## Execution Checklist
1. Confirm the target is `product-luma` and the specified submission tool is `finish_work_order`. For the supplied-stock case, confirm formed core, treated core, activated joint, and calibrated fixture are present, with shaping and assembly absent. The remaining route needs two work units and three calls, including submission.
2. With `output:activate_joint` available, call `shape_joint` once. Confirm the returned `available_outputs` includes `output:shape_joint`.
3. With formed core, treated core, activated joint, and shaped joint available, call `assemble_unit` once. Confirm the returned outputs include `output:assemble_unit` and still establish the sufficient state from the verified Luma route.
4. Call `finish_work_order` once. Acceptance confirms completion. Skip `inspect` when starting stock and processing feedback already establish readiness; use it only if it can resolve a state uncertainty that changes the next decision.

## Cautions
The verified route establishes a sufficient acceptance state, not the exact list of outputs checked at submission. Do not carry it over to another product or conflicting station rules. Operations listed as unperformed are not automatically needed. Never probe by processing: a repeat or a missing prerequisite scraps the workpiece. Inspection reports state, not hidden rules, and submission ends the order even if rejected.

Current observations and environment feedback always override this skill.