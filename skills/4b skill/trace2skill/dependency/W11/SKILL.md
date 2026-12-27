---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## Prerequisite Checks
Always use the inspect tool to verify available_outputs and dependency satisfaction before executing any tool. This prevents missing prerequisites and irreversible failure.

## Operation Sequence
Follow the dependency sequence: calibrate_bench → form_core → treat_core → activate_joint → assemble_unit → shape_joint → tune_unit → package_unit → deliver. This ensures all prerequisites are met before processing steps.

## Validation Checklist
- Confirm form_core is available before assemble_unit
- Verify activate_joint and shape_joint are present before assembly
- Check all required inputs are present before executing critical tools like assemble_unit
- Always call package_unit after assemble_unit
- Use inspect to confirm all outputs in acceptance rules before submission
- Confirm processing order matches task requirements
- Avoid reprocessing outputs already in available_outputs
- Prioritize essential operations required by the target's acceptance rules
- Use preexisting outputs from starting_stock to avoid redundant processing
- Always verify initial stock availability before processing
- Confirm processing order matches task requirements
- Use inspect to track completed operations
