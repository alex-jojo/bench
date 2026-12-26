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
1. **Verify all prerequisites**: Confirm required inputs (e.g., `shape_joint`) are completed before initiating operations like `assemble_unit`.
2. **Avoid redundant processing**: Check starting_stock and available_outputs before executing steps; do not repeat operations already satisfied by initial stock.
3. **Resource management**: Only perform steps that contribute to the target deliverable to prevent unnecessary work unit consumption.

### Dependency Validation
1. Read the target's acceptance rules and starting stock
2. Verify tool prerequisites against available_outputs and task instructions
3. Avoid executing operations not explicitly required by the target

### Inspection Protocol
- Always use `inspect` after every operation to track progress
- Confirm output completeness before submission
- Backtrack and complete missing steps if any required output is missing

### Processing Sequence
Follow validated sequences: treat_core → form_core → shape_joint → activate_joint → calibrate_bench → assemble_unit → tune_unit → package_unit. Verify starting_stock contains form_core, calibrate_bench, and treat_core.

See [Workflow Patterns](references/workflow-patterns.md) for validated operation sequencing examples.


## New Section

## Critical Workflow Steps
1. **Prerequisite Check**: Run `inspect` to confirm all inputs for a tool are available in `available_outputs`.
2. **Target Alignment**: Execute only tools that produce outputs required by the target acceptance rule.
3. **Progress Validation**: After each processing step, use `inspect` to track completed operations and available outputs.
4. **Submission Safeguard**: Never submit without first confirming all target outputs are present via `inspect`.

## Validation Checkpoints

1. After each operation, call `inspect` to confirm outputs match expected dependencies.
2. Always check `episode_completed_operations` to ensure no steps are skipped.
3. Final submission requires matching `available_outputs` exactly to the target's acceptance rule.
4. Confirm work unit consumption matches expected values before submission.

## File references/workflow-patterns.md

## Workflow Patterns

### Core-Forming Sequence
1. `inspect` confirms `output:treat_core` is in starting_stock.
2. Execute `form_core` directly using `output:treat_core`.
3. Validate `output:form_core` via `inspect` before submission.

### Joint Activation Sequence
1. `shape_joint` → `activate_joint` (if `output:shape_joint` exists)
2. `calibrate_bench` must follow `activate_joint` in product orders

### Assembly Sequence
1. `assemble_unit` requires all prior operations to complete
2. `tune_unit` must follow `assemble_unit`
3. `package_unit` completes the product workflow

### Submission Rule
Use `finish_work_order` only when `available_outputs` exactly match the target's acceptance rule (e.g., `output:form_core` for local orders).

