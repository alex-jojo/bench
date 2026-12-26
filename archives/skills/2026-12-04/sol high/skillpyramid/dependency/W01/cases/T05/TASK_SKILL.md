# Plan a Local Shaped-Joint Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Make `output:shape_joint` available on the supplied workpiece and obtain acceptance through the designated `finish_work_order` tool. This local order does not require a finished product or delivery.

## Possible Strategies
If the shaped joint is already available, submit directly. If the activated joint is available but the shaped joint is not, verified matching evidence supports shaping once and then submitting. If neither output is available, work backward from shaping using confirmed station inputs. End each prerequisite branch at an available output, count each missing producer once, and order the producers so their inputs are ready before they run.

## Retrieved Lessons
- The local shaping record shows that `output:activate_joint` alone was sufficient for `shape_joint`. This establishes a two-call route from activated stock, including submission. It does not show that activation is necessary or that shaping can run from blank stock.
- Product and delivery traces show shaping after activation, but a successful sequence does not prove that each preceding operation was required. Do not import their extra processing or acceptance criteria into this local order.
- Starting stock and successful processing responses are the primary evidence of what is available. When they settle the next decision, a separate inspection adds a call without improving the plan.

## Execution Checklist
1. Read the target, submission tool, stock, and budgets. The supplied order starts with no listed processing outputs, 24 work units, and 32 calls. If `output:shape_joint` is already available in the current state, use `finish_work_order` without further processing.
2. Select a route supported by the current rules or matching evidence. With `output:activate_joint` available under the verified conditions, call `shape_joint` once. From blank stock, establish whether `shape_joint` is legal directly. If activation is confirmed necessary, establish the inputs for `activate_joint` and how to obtain any that are missing before calling it. The supplied tool descriptions name outputs, not inputs; they do not establish a blank-stock route.
3. Budget one work unit and one call per missing operation, plus one submission call. Before each processing call, verify that its output is needed and absent, the operation has not already been completed, all required inputs are available, and a work unit remains. Update the known state from each successful response.
4. Use `inspect` only if uncertainty about available outputs, completed operations, or resources would change the next decision. It costs a call, consumes no work units, and is not documented to reveal prerequisite rules.
5. Once the latest reliable state confirms `output:shape_joint`, call `finish_work_order` once and check the acceptance result. Do not add unrelated processing or use `deliver` for this local order.

## Cautions
Never use a processing call to test a suspected dependency. A missing prerequisite or repeated operation permanently scraps the only workpiece. Do not infer inputs from station names, listing order, or successful traces with richer stock. If blank-stock legality is still unresolved, leave the route unverified rather than guessing or submitting without the target.

Current observations and environment feedback always override this skill.