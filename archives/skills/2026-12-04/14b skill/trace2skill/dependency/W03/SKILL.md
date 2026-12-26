# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer processing dependencies and reuse existing outputs from starting_stock to minimize steps. Prioritize direct processing for single-step goals and verify output availability before submission. Follow the public task/tool interface for the current work order.


## Leveraging Inspection
Use the `inspect` tool before critical steps to validate available_outputs and remaining resources. Refer to [inspection checklist](references/inspection-checklist.md) for detailed validation steps.


## Resource Optimization Checklist
- [ ] Verify starting_stock contains `treated_core`, `formed_core`, and `calibrated_fixture` before processing
- [ ] Confirm each step's prerequisites are met (e.g., `shaped_joint` required for `assemble_unit`)
- [ ] Track work units to avoid exceeding limits during processing


## Submission Criteria
Use `finish_work_order` only when all required outputs (e.g., `treat_core`, `form_core`, `assemble_unit`) are available. Verify completion of all product acceptance rules before submission to avoid premature submission failures.


## Verification Checkpoints
1. Use `inspect` after each processing step to validate available_outputs
2. Cross-reference outputs with the target's acceptance rules
3. Confirm all required components (e.g., `assemble_unit`, `package_unit`) are completed before submission
4. Prioritize processing steps that directly contribute to the final target
5. Check starting_stock for existing outputs that may satisfy prerequisites


## Processing Order Guidelines
Prioritize core-related operations (`form_core`, `treat_core`) before joint-related operations (`shape_joint`, `activate_joint`) to establish foundational product elements first. Follow sequential assembly: `activate_joint` → `shape_joint` → `assemble_unit` → `package_unit` → `tune_unit` where applicable.


## Best Practices

- **Direct Target Processing**: Execute the exact operation required to fulfill the target output (e.g., `calibrate_bench` for a calibrated fixture output) without unnecessary steps.
- **Verify Completion**: Use `inspect` after critical operations to confirm outputs are available before submission.
- **Inspection-First**: Begin with `inspect` to assess available resources and completed operations, then plan the minimal action sequence.
- **Resource Utilization**: Check starting_stock first. Reuse pre-present outputs like 'formed core' and 'treated core' to avoid redundant processing.

## Critical Workflow Checks
1. **Inspect starting_stock first** - Always verify available outputs before initiating processing.
2. **Confirm output completeness** - Use `inspect` to validate all required outputs exist before submission.
3. **Skip unnecessary steps** - For single-output targets, execute direct processing without intermediate operations.


## File references/inspection-checklist.md

---
name: inspection-checklist
description: Steps to validate workpiece state before critical operations
---

# Inspection Checklist

1. Call `inspect` to read `available_outputs` and remaining work units
2. Cross-reference required inputs for your target tool (e.g., `package_unit` needs `tune_unit`)
3. Verify all prerequisites exist in `available_outputs`
4. Confirm no redundant operations were completed that waste resources
5. Proceed only if all dependencies are satisfied

