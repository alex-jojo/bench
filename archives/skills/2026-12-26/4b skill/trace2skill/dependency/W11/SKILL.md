---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. **Verify prerequisites** before executing any tool: Check `available_outputs` and `episode_completed_operations` for required inputs.
2. **Follow strict operation sequence**: form_core → activate_joint → assemble_unit → tune_unit. Complete core processing before assembly, and assembly before joint shaping.
3. **Inspect after each step**: Use `inspect` to confirm available_outputs and remaining resources before tool calls.
4. **Reuse completed outputs**: Align operations with existing outputs to minimize calls.
5. **Validate dependencies**: Ensure all required outputs (e.g., treated core, shaped joint) are available before executing critical tools.
6. **Check initial stock**: Confirm required inputs (e.g., treat_core) are present in starting_stock before processing.

### Key Principles
- Always identify the exact tool producing the target output
- Skip redundant operations not required by acceptance rules
- Use `finish_work_order` immediately after achieving the target
- Verify output matches acceptance criteria before submission


### Workflow Steps
1. Analyze target output requirements
2. Find direct tool producing the target output
3. Execute only necessary operations
4. Submit when output meets acceptance criteria

### Starting Stock Checks
Check starting_stock for pre-existing outputs to avoid redundant processing. Follow the sequence: calibrate_bench → form_core → treat_core → activate_joint → shape_joint → assemble_unit → tune_unit → package_unit. Verify all prerequisites are met before proceeding.

### Resource Optimization
Optimize resource use by reusing available outputs and avoiding redundant steps. Track work units carefully to ensure successful processing.

### Submission Guidance
Submit only when all acceptance rules are met. Final submission requires: calibrated_fixture, formed_core, treated_core, shaped_joint, assembled_unit, tuned_unit, packaged_unit.


## Verification Patterns

Use `inspect` after every processing step to confirm `available_outputs` and `episode_completed_operations`. For critical tools like `form_core` and `assemble_unit`, explicitly check prerequisites in `available_outputs` before execution. Always follow dependency chains: treat_core → calibrate_bench → treat_core → tune_unit → assemble_unit.