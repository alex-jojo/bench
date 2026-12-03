# Plan Product-Luma Work Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Qualify `product-luma` without scrapping the workpiece or performing unnecessary processing. A product order requires every output in its acceptance rule, not merely a successful station operation or a matching call count.

## Possible Strategies
Start with the full acceptance set and work backward. For each missing output, identify its producer and trace that station’s missing prerequisites. Stop tracing a branch when its output is already available, count shared prerequisites once, and order the remaining operations so each runs only when all its inputs are present. With complete rules and known state, the minimum is one call per distinct missing operation plus one submission call.

## Retrieved Lessons
- **Luma evidence is specific to the starting stock.** In the recorded order with only `output:activate_joint` supplied, treatment, shaping, and forming provided three of four missing outputs. Calibration succeeded but was unnecessary for that order, and submission was rejected. The fourth output was one of assembly, packaging, or tuning; the trace did not establish which. The stock-aware planning skill mentions a verified Luma route from treated stock but does not supply its steps.
- **A successful call shows what was sufficient, not what was necessary.** In the retrieved W01 traces, `treat_core` ran with only activated joint stock, `shape_joint` ran with only activated joint stock in a local order, and `form_core` ran with only treated core stock in a Nova order. `assemble_unit` ran with formed core, treated core, activated joint, and shaped joint outputs before calibration, tuning, or packaging. Use these as evidence of legal states under matching rules, not as exact prerequisite lists or as a Luma recipe.

## Execution Checklist
1. Confirm the target, stock, and designated submission tool. This order targets `product-luma`, starts with no listed processing outputs, has 24 work units and 32 calls, and specifies `finish_work_order`.
2. Establish the current acceptance set and the prerequisites of each missing producer from applicable rules or a verified route that matches the target and stock. The action descriptions identify station outputs, but do not give the full Luma acceptance set or station inputs. If the evidence is incomplete, do not guess a blank-stock route.
3. Count the distinct missing operations. Budget one work unit and one call per operation, plus one call for submission. If all acceptance outputs are already available, skip processing.
4. Before each processing call, confirm that the operation is still needed, has not already run, and has all inputs and a work unit available. After it succeeds, update the state from `available_outputs`. Use `inspect` only if uncertainty about outputs, completed operations, or resources affects the next decision; it costs a call and is not a recipe lookup.
5. Once the full acceptance set is present, call `finish_work_order` once. Acceptance, not the number of calls used, confirms completion.

## Cautions
Never probe a prerequisite with a processing call: a missing input or a repeated operation permanently scraps the workpiece. Do not substitute Nova’s or delivery’s route for Luma’s, or assume that a legal station operation is needed. Submission ends the order, so do not use it to test an incomplete acceptance set.

Current observations and environment feedback always override this skill.