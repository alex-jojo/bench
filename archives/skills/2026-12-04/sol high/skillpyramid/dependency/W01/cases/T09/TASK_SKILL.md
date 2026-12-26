# Plan Stock-Aware Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver one qualified product in the fewest safe calls. Determine what the order accepts, what the workpiece already contains, and which missing outputs must be produced before submission.

## Possible Strategies
Work backward from every output in the delivery acceptance rule. For each missing output, find its producer and trace that producer’s confirmed inputs. Stop tracing a branch at an available output and count shared prerequisites only once. Schedule the remaining operations so that all inputs are present before each call.

If the acceptance rule or prerequisite list is incomplete, use a verified route only when its rules and starting state match the current order. A successful trace can establish that a station was legal with a particular set of outputs, without proving that every output in that set was required.

## Retrieved Lessons
- `dependency-w01-r08` records a minimum delivery route with `output:form_core`, `output:treat_core`, and `output:activate_joint` already supplied: `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` → `deliver`. It used five work units and six calls. The route does not establish how to produce the three stocked outputs from blank stock. It also shows that calibration was not needed before assembly in that state.
- `dependency-w01-r04` shows that activated joint alone was sufficient for `shape_joint` under the recorded rules. `dependency-w01-r06` shows that `calibrate_bench` could run from blank listed stock. Neither local trace establishes the delivery acceptance rule.
- `dependency-w01-r09` shows that `form_core` was legal with only treated core stocked and that the two outputs were not interchangeable for Nova. It does not establish whether forming is legal from blank stock or whether Nova’s acceptance rule applies to delivery.
- `dependency-w01-r16` shows that formed core, treated core, activated joint, shaped joint, and assembled unit were insufficient for `tune_unit`. The successful delivery trace tuned with those five outputs plus calibration and before packaging. If the traces use the same fixed station rules, this identifies calibration as a tuning prerequisite; it does not identify every tuning prerequisite.

## Execution Checklist
1. **Read the target and stock.** For this order, `delivered` is the requested result, not the list of qualifying outputs. The submission tool is `deliver`. No listed processing outputs are supplied; the initial budget is 24 work units and 32 calls.
2. **Confirm the missing plan.** Use the current delivery acceptance rule and station inputs if available. Otherwise, use only evidence that applies to the current rules and state. The stocked delivery route is evidence for what to do once its three starting outputs are present under the same rules, not a complete route from blank stock. The supplied descriptions name station outputs but do not establish the missing prefix.
3. **Check each processing call.** Confirm that the operation belongs in the plan, its output is absent, it has not already been applied, all required inputs are present, and a work unit remains. Check that the remaining budget covers the rest of the processing plus one submission call. After each success, reconcile `available_outputs` with the plan before proceeding.
4. **Inspect only when state is uncertain.** Use `inspect` if uncertainty about outputs, completed operations, or resources changes the next decision. It costs a call and is not documented as revealing acceptance rules or station prerequisites. Skip it when starting stock and processing feedback already establish the state.
5. **Submit once.** When every required delivery output is confirmed, call `deliver`. Do not substitute `finish_work_order`. Delivery acceptance, not the completion of a station, is the success criterion.

## Cautions
Never test a suspected prerequisite by processing: a missing input or repeated operation permanently scraps the workpiece. Do not use submission to test acceptance; it ends the order. If available evidence cannot establish a safe next step, leave that step unresolved rather than guessing from station names, tool order, or a different product recipe. With complete rules and state, the call minimum is one per distinct missing required operation plus one submission.

Current observations and environment feedback always override this skill.