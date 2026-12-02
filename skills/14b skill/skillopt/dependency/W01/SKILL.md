

## Core Processing Principles
Always process only the steps required to achieve the target output, based on the starting_stock information provided in the task description. Avoid redundant operations that produce already-available outputs. Perform processing steps in the order required by the task's acceptance rules, reusing available outputs to minimize calls.

## Submission Protocol
Use the submission tool explicitly specified in the task (e.g., `finish_work_order` or `deliver`) only when all required outputs are available and the workpiece meets the target criteria. Once all required outputs for the target are completed, immediately use the designated submission tool to end the work order without unnecessary delays.

## Inspection Heuristics
Only perform inspection when the starting_stock information is ambiguous or incomplete. When prerequisites are explicitly stated in starting_stock, proceed directly to required processing steps. Avoid redundant inspection after processing steps that are confirmed by starting_stock.

## Operation Sequencing
Follow input dependencies explicitly: execute a processing step only if all its required inputs are present in available_outputs or starting_stock. Avoid unnecessary steps like calibration unless explicitly required by the target output.
