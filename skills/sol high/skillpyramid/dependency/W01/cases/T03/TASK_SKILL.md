# Plan Nova from Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a `product-nova` order without redoing supplied processing or spending calls on stations outside the Nova route.

## Possible Strategies
Start with the designated submission tool and the Nova acceptance rule, if disclosed. Work backward from each missing acceptance output, stop at outputs already available, and count shared prerequisites only once.

When the full rule is not disclosed, use a verified Nova route under the same station and acceptance rules. Omit a station whose output is already supplied if doing so preserves the output inventory needed by the remaining steps. A successful trace establishes that its inputs were sufficient and its final state was accepted; it does not reveal every direct prerequisite or acceptance check.

## Retrieved Lessons
The verified Nova route from treated-core stock produced formed core, activated joint, shaped joint, assembled unit, calibrated fixture, and tuned unit, in that order, then was accepted. It was optimal without packaging or inspection. A separate Nova run reused a supplied calibrated fixture, confirming that stocked outputs can replace their producing steps.

A local shaping trace succeeded with activated joint as its only listed output, so that stock is sufficient for shaping under the recorded rules. A local tuning trace scrapped the workpiece when it tried tuning immediately after assembly without calibration or packaging. The successful Nova route shows that calibration before tuning works without packaging. The Luma route supports reusing treated core, but its earlier submission point does not apply to Nova.

## Execution Checklist
1. Confirm that the target is `product-nova`, the designated submission tool is `finish_work_order`, and the supplied outputs are `output:form_core`, `output:treat_core`, and `output:activate_joint`. Do not rerun their producers.
2. Reserve four work units and five calls, including submission. With this stock, the four processing calls are minimal: a shorter route would also shorten the verified minimum from treated-core-only stock after adding the two calls that produce formed core and activated joint.
3. Preserve the verified order below. Before each processing call, confirm that its output is absent and that the listed inventory is present. The listed inventory is sufficient evidence for the matching route, not a claim that every item is a direct prerequisite.
   - Run `shape_joint` with the supplied stock. Confirm `output:shape_joint` was added.
   - Run `assemble_unit` with the supplied stock and shaped joint present. Confirm `output:assemble_unit` was added.
   - Run `calibrate_bench` with the same inventory plus the assembled unit. Confirm `output:calibrate_bench` was added.
   - Run `tune_unit` with the same inventory plus the calibrated fixture. Confirm `output:tune_unit` was added.
4. Compare the reported `available_outputs` with the verified accepted inventory: the three supplied outputs and the four new outputs. If the current order provides an explicit acceptance rule, verify that rule as well. Submit once with `finish_work_order` and confirm acceptance. Use `inspect` only if an unresolved inventory or budget question affects the next decision.

## Cautions
Do not infer that a downstream stock output makes its unlisted upstream outputs available. Do not treat the recorded sequence as proof that every adjacent pair is a mandatory dependency, or reorder it without evidence. If the stock or rules differ, replan from the applicable rules or a matching verified trace. Inspection reports state, not hidden station or acceptance rules. A repeated operation or a call with a missing prerequisite can permanently scrap the workpiece, and submission ends the order; neither is a safe probe.

Current observations and environment feedback always override this skill.