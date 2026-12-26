---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before executing any tool:
1. **Verify prerequisites**: Use `inspect` to confirm all required inputs are in `available_outputs`. Missing inputs void the workpiece.
2. **Prioritize core steps**: Complete `form_core`, `shape_joint`, and `calibrate_bench` before `assemble_unit`/`tune_unit` to ensure essential components are ready. Validate prerequisites for critical operations like `calibrate_bench`.
3. **Avoid non-essential actions**: Only execute tools directly needed for the target output's acceptance rules (e.g., `package_unit` for product orders). Unrelated steps (e.g., `activate_joint`) should be deferred.
4. **Track progress**: After each operation, use `inspect` to validate progress toward acceptance rules and ensure no prerequisites are skipped.
5. **Prevent irreversible errors**: Verify all acceptance rule outputs are complete before submission. Processing is single-use and cannot be repeated.

### Dependency Verification Checklist
- Always check `available_outputs` and `starting_stock` before processing
- Confirm each operation's output is required by the target
- Avoid executing steps not directly needed for the final deliverable
- Verify prerequisites are fulfilled before initiating processing

**Critical Warning**: Redundant steps consume work units and create dependency gaps that break critical operations like packaging.


## New Section

## Critical Workflow Steps
1. **Check starting_stock** for pre-supplied outputs (`treated_core`, `shaped_joint`, `activated_joint`)
2. **Process in sequence**: `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`
3. **Validate outputs**: Confirm all required outputs are in `available_outputs` before using `deliver`
4. **Submit with `deliver`** for product orders, `finish_work_order` for local targets