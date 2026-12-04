

## Processing Order Rules
Always perform processing steps in an order that satisfies their prerequisites. For example, form_core must be completed before assemble_unit if required by the workflow.

## Resource Efficiency
Minimize calls by reusing outputs from starting_stock and avoiding redundant processing. Only perform steps strictly necessary to meet required outputs.

## Submission Tool Usage
Always use the submission tool explicitly specified in the task (e.g., `deliver` for product delivery, `finish_work_order` for local outputs) when the required output is met. This ensures proper order closure and avoids submission errors.

## Inspection and Verification
Use the `inspect` tool to verify available outputs and completed operations when unsure about the current state. Before submission, ensure all required outputs are explicitly produced and meet acceptance rules.
