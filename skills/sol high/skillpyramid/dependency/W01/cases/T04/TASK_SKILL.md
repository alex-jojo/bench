# Plan a Local Output from Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the named local output and submit it with the order’s designated tool. Do not build a full product when the order requires only one output.

## Possible Strategies
Start with the acceptance requirement. If the named output is already available, submit directly. Otherwise, identify its producer and work backward through its confirmed inputs. Stop tracing each branch when you reach an available output, and count shared missing operations only once. Execute the resulting plan with all inputs present before each call.

## Retrieved Lessons
A legal operation is not necessarily a required operation. Use traces that match the current rules and stock to establish what can run, but do not infer a dependency merely because one station ran before another.

In the recorded Nova run, `form_core` ran first with only `output:treat_core` supplied. That establishes that treated stock was sufficient to run forming in that run. It does not establish whether treated stock is necessary or whether forming can run from blank listed stock. Also, `output:treat_core` does not satisfy a request for `output:form_core`.

## Execution Checklist
1. Read the named output, starting stock, submission tool, and budgets. The formed-core order requires `output:form_core`, starts with no listed processing outputs, has 24 work units and 32 calls, and specifies `finish_work_order`.
2. Match the missing output to `form_core`. The supplied action description identifies its output, not its inputs. Establish the inputs from applicable rules or verified evidence before choosing the first operation. If forming is confirmed legal directly from this stock, the minimum is two calls: `form_core`, then `finish_work_order`. If forming has required inputs, plan only their missing, confirmed producers. The supplied evidence does not verify a route from this starting state.
3. Before each processing call, confirm that the operation has not already been completed, its output is still needed, all inputs are available, and enough work units and calls remain. Reserve one call for submission. Update the plan from the reported `available_outputs`.
4. Use `inspect` only if a material question about outputs, completed operations, or resources remains. Its operation history covers the current order, not the processing represented by starting stock.
5. Once `output:form_core` is confirmed available, call `finish_work_order` once and check the acceptance result. Do not use `deliver` for this local order.

## Cautions
Never use processing to test an unconfirmed prerequisite. A missing input or repeated operation permanently scraps the workpiece. Inspection costs a call and reports state, not station dependencies; it cannot resolve an unknown rule by itself. Do not add calibration, treatment, or any other station as a precaution without evidence that it is required.

Current observations and environment feedback always override this skill.