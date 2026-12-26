# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Reference Materials
For detailed examples of inspect usage and starting_stock validation, see [references/dependency-checks.md](references/dependency-checks.md). For workflow patterns and edge cases, see [references/workflow-patterns.md](references/workflow-patterns.md).


## Submission Guidelines
- Use `finish_work_order` for product-luma targets unless alternative submission methods are explicitly required by the work order configuration.
- Use `deliver` only when all product acceptance rules are satisfied.
- Verify submission_tool specification in task instructions before finalizing.


## Common Pitfalls to Avoid
- Skipping `inspect` before submission (even if partial progress seems complete)
- Assuming single operations (like `form_core`) satisfy multi-output acceptance rules
- Overlooking mandatory steps like `assemble_unit`/`package_unit` for product-luma qualification


## Verification Checklist
1. After processing each operation, run `inspect` to check `available_outputs` and `new_required_outputs_completed` metrics
2. Cross-reference completed outputs with the target product's acceptance rule (e.g., product-luma requires 5 specific outputs)
3. Only proceed to submission when `new_required_outputs_total` equals `new_required_outputs_completed`


## Critical Workflow Checks

1. **Verify Prerequisites First**: Before executing final steps like `package_unit`, use the `inspect` tool to confirm all required inputs are present in available_outputs. Check acceptance rules for the target output explicitly.

2. **Mandatory Inspection**: Always run `inspect` before attempting operations that consume work units. This reveals missing dependencies (e.g., `tune_unit`) and prevents irreversible failures.

3. **Avoid Redundant Processing**: Skip tools unrelated to the target deliverable (e.g., `activate_joint`, `shape_joint`). Only perform operations directly required by the target's acceptance rules.

4. **Leverage Starting Stock**: Confirm pre-existing outputs (e.g., `form_core`, `treat_core`) meet the target's requirements before initiating new processing. Do not assume completeness.


## Workflow Constraints

- **Resource efficiency**: Consume work units only for operations confirmed as prerequisites through inspection.
- **Order dependency**: Follow the sequence: inspect → verify prerequisites → execute processing → repeat as needed.
- **Terminal validation**: Use `inspect` before final submission to ensure all acceptance rules are satisfied.


## Verification Checkpoints

1. **Inspect before critical operations**: Always use the `inspect` tool to verify available outputs and prerequisites before executing operations like `assemble_unit` or `tune_unit`.
2. **Confirm prerequisites explicitly**: Use inspection to confirm all required inputs are available, even if they seem obvious (e.g., skipping `form_core` if `treat_core` is already present in starting_stock).
3. **Prioritize target-dependent processing**: Only execute steps directly contributing to the target output. Avoid speculative operations like unnecessary joint shaping or calibration unless explicitly required by inspection results.


## Prerequisite Verification
Always use the `inspect` tool to confirm required inputs for any processing step before execution. Verify that all prerequisites (e.g., calibrated fixture, treated core) are present in available_outputs or starting_stock. For example, `shape_joint` requires `output:activate_joint`, which must be validated via inspection. Do not assume input requirements for tools.


## Processing Sequence Rules

Always follow the observed successful sequence:
1. Shape joint (shape_joint) →
2. Treat core (treat_core) →
3. Form core (form_core) →
4. Assemble unit (assemble_unit) →
5. Tune unit (tune_unit) →
6. Package unit (package_unit)
This sequence ensures prerequisite outputs are available for subsequent steps.

## Submission Validation

Before calling finish_work_order:
- Use `inspect` to confirm all required outputs are in available_outputs
- Verify episode_completed_operations matches the required sequence
- Ensure no processing steps are missing or repeated

## File references/dependency-checks.md

# Dependency Checks Guide

**Examples:**
- Use `inspect` before `tune_unit` to confirm `output:assemble_unit` is available.
- Skip `form_core` if `treat_core` is present in starting_stock.
- Validate `calibrate_bench` prerequisites via inspection before execution.

## File references/workflow-patterns.md

# Workflow Patterns
## Single-Operation Fulfillment
- Use `calibrate_bench` directly when output:calibrate_bench is the target.
## Multi-Step Assembly
- Follow the sequence: shape_joint → treat_core → form_core → assemble_unit → tune_unit → package_unit.

