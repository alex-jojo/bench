

## Inspection-First Workflow
Always inspect first to check available outputs and starting stock. This establishes baseline state before any processing steps.

## Required Output Dependency Check
Before executing any processing step, verify if the target output's acceptance rules are satisfied with current available_outputs. Only perform processing steps that contribute to the required output's dependency chain.

## Sequential Processing
Process required components in the order specified by the task's acceptance rules. Complete all prerequisite operations before proceeding to subsequent steps.

Use inspection to confirm all necessary processing has been completed before proceeding to final steps.
