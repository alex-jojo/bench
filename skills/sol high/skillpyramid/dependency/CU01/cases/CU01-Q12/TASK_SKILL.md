# Stock-First Installation Planning

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit a single work image with every requested output ready, using the fewest calls and avoiding irreversible installation errors.

## Possible Strategies
Compare `required_output` with the confirmed ready outputs before tracing prerequisites. If all requested outputs are ready, submit directly. Otherwise, work backward from the missing targets and stop tracing each branch when you reach an output that is already ready. Plan only the missing installations supported by applicable prerequisite rules or verified evidence.

## Retrieved Lessons
- The Print and Screen routes show how to reach missing outputs; they are not procedures to replay when those outputs are already supplied. A successful route shows that the recorded order was sufficient, not that each step was necessary or that the route was shortest.
- The Text and supplied-stock examples show how confirmed stock can shorten a route. Check readiness before each proposed installation and update it only on confirmed success.
- The Layout and PDF examples reinforce submitting as soon as the full request is satisfied. An available or previously successful installation is not a reason to add it to the order.

## Execution Checklist
1. Parse every required output. Initialize the ready set from `starting_stock` and use newer `available_outputs` or successful receipts to track the current image. `episode_completed_operations` records only successful operations in this episode; a supplied output need not appear there.
2. If every requested output is ready, call `submit_installation` without inspecting or installing. In CU01-Q12, both `preview_ready` and `print_ready` are in `starting_stock`. Submission alone is the one-call minimum and uses zero work units.
3. If an output is missing, map it to its listed installation tool and establish a supported prerequisite order. Check that one work unit is available per planned installation and that the call budget covers the installations, any necessary inspection, and submission. Use `inspect` only when it can resolve material uncertainty about readiness or resources.
4. Before each installation, confirm that its output is absent and that the current state supports the step. Check the receipt before counting the output as ready. Once every requested output is confirmed, call `submit_installation` and check the receipt for acceptance.

## Cautions
Reinstalling an output that is already ready or installing with a missing prerequisite voids the only image. Do not probe legality through installation, infer prerequisites from component names, or reorder steps without evidence that they are independent. Inspection costs a call even though it uses no work units, and it does not establish unknown prerequisites. With no work units left, an installation has no effect. An `invalid_action_format` receipt means no action executed; do not update readiness from it.

Current observations and environment feedback always override this skill.