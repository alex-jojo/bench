---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



## Verification Steps
- Use `inspect` to confirm all required outputs from acceptance rules are present
- If missing, complete missing processing steps in dependency order
- Only proceed to `deliver`/`finish_work_order` when all outputs are available



## Tool Call Sequence
Always call operations in this order: form_core → treat_core → activate_joint → shape_joint → assemble_unit → package_unit. Avoid repeating completed operations. Use `inspect` regularly to validate available_outputs and episode_completed_operations before proceeding.



## Pre-Processing Checks
Before calling any processing tool, verify:
1. All required inputs are available in starting_stock or previously completed operations
2. Required outputs for the current step are present in available_outputs
3. No assumptions should be made about unspecified inputs

## Dependency Validation
For each tool call:
- Check prerequisite outputs are available
- Confirm all acceptance rule requirements are met
- If missing, skip the tool call and inspect available_outputs


## Processing Order

- Always process operations in the sequence required by acceptance rules
- Use outputs from earlier steps as prerequisites for later steps
- Do not skip or reorder operations without explicit permission