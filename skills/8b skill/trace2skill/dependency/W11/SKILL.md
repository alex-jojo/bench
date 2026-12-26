# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Checks
1. **Verify tool prerequisites**: Cross-check each tool's required inputs against its description, available_outputs, and starting_stock before execution.
2. **Prioritize direct dependencies**: Execute only operations whose outputs are explicitly required by the target deliverable's acceptance rule.
3. **Leverage starting_stock**: Check if inputs are already available to avoid redundant processing.
4. **Inspect before proceeding**: Use `inspect` to confirm available_outputs, remaining resources, and completed operations before initiating new steps.

### Workflow Optimization
- **Target alignment**: Focus solely on operations contributing to the final deliverable; avoid non-essential steps like `treat_core` or `calibrate_bench` unless required.
- **Resource management**: Maintain at least 5 work units for critical operations. For `tune_unit`, ensure all five prerequisites (activate_joint, assemble_unit, form_core, shape_joint, treat_core) are completed before execution.


## New Section

## Critical workflow checks
1. Read starting_stock and target requirements fully
2. Apply learned dependencies directly when inputs are available
3. Submit only when required outputs are produced and validated
4. Verify pre-existing outputs like 'treat_core' before processing
5. Confirm output meets acceptance criteria before submission

## New Section

## Workflow Patterns
See [references/workflow-patterns.md](references/workflow-patterns.md) for optimal call sequences and dependency resolution strategies.
## Critical Workflow Guidance
1. **Verify prerequisites**: Use `inspect` to confirm all required inputs are available before calling tools. Critical outputs like `assemble_unit` must complete before `package_unit`.
2. **Avoid non-essential operations**: Skip tools like `calibrate_bench` or `tune_unit` unless explicitly required by the acceptance rule.
3. **Validate dependencies**: Trace from target output to `starting_stock` using acceptance rules. Confirm outputs are completed via `episode_completed_operations`.
4. **Mandatory inspection**: Always execute `inspect` before critical steps like `package_unit` or submission. This prevents missing prerequisites and irreversible failures.
5. **Track progress**: Regularly check `available_outputs` to ensure all required outputs are completed before submission.
6. **Package explicitly**: Execute `package_unit` for delivery targets to prevent premature submission.
7. **Correct submission**: Use `finish_work_order` for local targets and `deliver` for product targets when required outputs are present in `starting_stock`.
8. **No reprocessing**: Inspect available_outputs before processing to avoid reprocessing completed operations.


## File references/workflow-patterns.md

## Workflow Patterns
### Direct Output Production
For local targets requiring single outputs (e.g., `output:activate_joint`), produce the output directly without intermediate steps. Example: R03 used `activate_joint` → `finish_work_order` in 2 calls.

### Submission Tools
Use `finish_work_order` for local targets and `deliver` for product/delivery orders. Always inspect available_outputs before submission to ensure all acceptance rules are met.

### Minimal Sequences
- Shape joint → finish_work_order
- Form core → assemble_unit → tune_unit → package_unit
- Treat core → assemble_unit (if pre-existing)

