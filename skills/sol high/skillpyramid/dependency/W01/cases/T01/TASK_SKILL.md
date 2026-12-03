# Plan Stock-Aware Local Orders

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the one output named in a local work order and submit it with the specified tool. Perform only the missing processing needed for acceptance.

## Possible Strategies
Start with the required output. If it is already available, submit directly. Otherwise, identify its producer and work backward through confirmed prerequisites. Stop tracing a branch as soon as its output is available, and count shared prerequisites only once. Run the missing operations in a legal order and reserve one call for submission.

## Retrieved Lessons
- The recorded calibrated-fixture order succeeded with `calibrate_bench` from empty listed stock. That establishes that no other listed station output was required for calibration under those conditions. The current order adds `output:treat_core`; with fixed prerequisite rules, that extra stock does not create another processing step.
- Stock establishes that an output is available, not that its upstream outputs are available. A successful sequence establishes that the operations were legal in that order, not that every preceding step was a prerequisite. Do not import product or delivery steps into a local order.

## Execution Checklist
1. Read the named output, starting stock, submission tool, and remaining budgets. For this order, the sole acceptance output is `output:calibrate_bench`, the stock contains only `output:treat_core`, and the specified submission tool is `finish_work_order`.
2. If `output:calibrate_bench` is already available, use `finish_work_order` directly: one call and no work units. Otherwise, with the stated stock and unchanged rules, confirm calibration has not already run and reserve one work unit and two calls. The supplied 24 work units and 32 calls are sufficient.
3. Run `calibrate_bench` once. Confirm that the successful response lists `output:calibrate_bench` in `available_outputs`. Do not process the treated core or any other unrelated output.
4. Once the target output is confirmed, call `finish_work_order` once and check its acceptance response. The minimum for the stated stock is two calls and one work unit. Skip `inspect` when stock and processing feedback establish the state; use it only if uncertainty about outputs, completed operations, or resources affects the next decision.

## Cautions
Never test a prerequisite by attempting processing. A missing input or repeated operation scraps the only workpiece. A processing attempt with no work units still costs a call and adds no output. Tool descriptions identify their outputs but may not list prerequisites, and inspection reports state rather than dependency rules. If feedback contradicts the plan, reassess before processing or submitting.

Current observations and environment feedback always override this skill.