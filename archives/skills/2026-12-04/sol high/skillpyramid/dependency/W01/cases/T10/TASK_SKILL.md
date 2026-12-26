# Plan Stock-Aware Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product with the fewest calls, including submission. Use the delivery order’s own acceptance rule; a route accepted for a named product does not necessarily qualify it for delivery.

## Possible Strategies
Start with the full delivery acceptance set and work backward from each missing output. If an output is already available, reuse it and do not trace its prerequisites unless another missing output requires them. For each missing output, identify its producer and recursively account for its confirmed inputs. Count shared operations once, then order the missing operations so every input is present before its station runs. If acceptance is already satisfied, submit directly.

A verified minimum-call route can substitute for reconstructing the dependency graph when it matches both the delivery target and starting state. A trace for a different target may establish that processing was legal in the recorded state, but not that it is needed for delivery.

## Retrieved Lessons
- The stock-aware planning skill distinguishes available outputs from operations completed during the current order. Use starting stock and processing feedback together; an empty completion history does not imply empty stock.
- The treated-core Luma and Nova traces both successfully ran `form_core`, `activate_joint`, `shape_joint`, and `assemble_unit` in that order. This shows a legal prefix under the recorded conditions, not a mandatory chain or a reason to run all four for delivery. Formed and treated core are separate outputs.
- In the local tuning trace, formed core, treated core, activated joint, shaped joint, and assembly were present, but `tune_unit` still failed for a missing input. The Nova trace succeeded at tuning after `calibrate_bench` and without packaging. That establishes a sufficient state in the Nova trace, not the exact tuning prerequisites or whether delivery needs tuning or packaging.

## Execution Checklist
1. Identify the designated submission tool and the complete acceptance set. For the treated-core delivery order, the tool is `deliver`; `delivered` is the submission outcome, not a station output.
2. Initialize the available set with `output:treat_core`. Do not call `treat_core` again or assume that `output:form_core` is also present.
3. Obtain the applicable acceptance and prerequisite rules, or a verified minimum route for the same target and stock. The supplied station descriptions identify producers but do not specify their required inputs, and the retrieved traces do not establish a complete minimum route for this delivery order. Do not turn those gaps into trial calls.
4. With a verified plan, budget one work unit and one call per distinct missing operation, plus one call and zero work units for submission. This order starts with 24 work units and 32 calls. Before each processing call, confirm that the output is still missing, the operation has not been completed, every required input is present, and at least one work unit remains.
5. After each successful operation, update the available set from `available_outputs`. Use `inspect` only when uncertainty about outputs, operations completed during the order, or resources could change the next decision. It costs a call and is not documented to reveal acceptance or prerequisite rules.
6. When every confirmed acceptance output is present, call `deliver` once and use its response to verify acceptance. Do not substitute `finish_work_order`.

## Cautions
A repeated operation or a processing attempt with a missing prerequisite scraps the only workpiece. With no work units left, a processing attempt has no effect but still costs a call. Reorder only operations known to be independent. Do not add speculative stations as a hedge or use terminal submission to test an incomplete acceptance set.

Current observations and environment feedback always override this skill.