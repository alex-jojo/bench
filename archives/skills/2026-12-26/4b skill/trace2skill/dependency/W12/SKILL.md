---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Prerequisite Checks
Always use the `inspect` tool to verify available_outputs before executing any processing operation. Confirm all required inputs are present in available_outputs and match the tool's specified requirements. Do not proceed to final steps until all prerequisites are fully met.

### Operation Order
Follow the sequence of operations as defined by the tool's requirements. Do not execute a tool unless all its inputs are available in available_outputs. Use `inspect` after each step to validate progress.

### Redundancy Avoidance
Only perform operations that directly contribute to the target output. Skip steps that don't provide required inputs for subsequent critical steps.


### Workflow Steps
1. Check starting_stock for pre-existing outputs before processing
2. Follow the sequence: calibrate_bench → form_core → treat_core → shape_joint → assemble_unit → package_unit → tune_unit
3. Inspect available_outputs after each processing step
4. Use `inspect` to verify progress against acceptance criteria
5. Submit when all required outputs are available in the target state

### Key Principles
- Always validate outputs with `inspect` before proceeding
- Reuse starting_stock outputs to minimize processing
- Follow the exact sequence of operations defined by acceptance rules


Failure Prevention:
- Do not bypass any required processing step in the output sequence
- Check available_outputs after each operation
- Validate intermediate outputs (e.g., activate_joint) with inspect before proceeding
- Only submit when all acceptance rules are met
- Use `finish_work_order` for submission when target output is achieved, not `deliver`


## Preprocessing Checks
Before initiating any processing step, verify:
1. Tool input requirements
2. Target's acceptance rules
3. Available_outputs from previous steps

## Target Acceptance Rules
Always review target's acceptance rules explicitly. Do not assume a step is sufficient without validating all required outputs.

## Operation Tracking
Maintain completed operations record (episode_completed_operations) to avoid reusing single-use tools. Check prerequisites before proceeding.

## Processing Order
 calibrate_bench → form_core → treat_core → shape_joint → assemble_unit → package_unit → tune_unit
