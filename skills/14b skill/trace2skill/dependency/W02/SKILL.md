# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Always validate tool prerequisites using inspect before execution, especially for critical steps like assembly. Follow the public task/tool interface strictly.


## Reference: Workflow Patterns
See [references/workflow-patterns.md](references/workflow-patterns.md) for detailed examples of calibration and submission workflows.


## Resource Efficiency Tip
Always check `work_units_remaining` before executing operations. Prioritize operations with the highest impact on required outputs.


## Submission Protocol
- Use `finish_work_order` for local targets when required output is available
- Confirm `output:form_core` is present before submission
- Avoid `deliver` unless explicitly instructed by product acceptance rules
- Use exact work_order_id format (e.g., `w01-suite-W02-training-R07`) for finish_work_order


## Product-Specific Output Checklists
- **product-luma**: Ensure 5 required outputs (`treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, and one of `assemble_unit`/`package_unit`/`tune_unit`) are completed
- **product-nova**: Track 6 required outputs and verify completion count before submission


## Critical Processing Order
Always use `shape_joint` (not `activate_joint`) before `assemble_unit`. Verify via `inspect` after core-forming and joint-shaping steps to confirm prerequisites are met before proceeding to assembly.


## Verification Checkpoints
- [ ] Confirm all inputs for a tool are available before execution
- [ ] Use `inspect` after `form_core`, `shape_joint`, and `calibrate_bench` to validate prerequisites
- [ ] Reference tool-specific input requirements from public tool descriptions
- [ ] Never assume implicit dependencies - treat all tools as requiring explicit validation


## Critical Workflow Steps
1. **Verify prerequisites first**: Use `inspect` to confirm required inputs for any operation before execution.
2. **Prioritize target dependencies**: Identify direct prerequisites of the final tool (e.g., `assemble_unit`) and ensure they are completed first (e.g., `treat_core` → `form_core` → `shape_joint` → `assemble_unit`).
3. **Track available outputs**: Maintain a running inventory of outputs after each step to cross-reference with target requirements.
4. **Use inspection systematically**: After critical operations (e.g., `calibrate_bench`, `form_core`, `shape_joint`), run `inspect` to validate available_outputs and operation status.
5. **Validate assembly prerequisites**: For `assemble_unit`, ensure `shape_joint`, `calibrate_bench`, and `treat_core` are explicitly present in available_outputs.


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed examples of successful calibration and submission workflows.
---

# Workflow Patterns for Calibration and Submission

## Direct Calibration Pattern
**When**: Target requires `output:calibrate_bench`
**Steps**:
1. Run `inspect` to confirm starting_stock and target.
2. Execute `calibrate_bench` immediately (no prerequisites needed).
3. Verify `output:calibrate_bench` via inspection.

## Submission Alignment Pattern
**When**: Required_output matches a single generated output
**Steps**:
1. After generating the required output, use `finish_work_order` with the target output name.
2. Confirm via inspection that `new_required_outputs_completed` = 1.

## Core/Joint Processing Sequence
**Order**: `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `finish_work_order`
**Validation**: Use `inspect` after each step to confirm outputs.

## Resource Efficiency Tip
Always check `work_units_remaining` before executing operations. Prioritize operations with the highest impact on required outputs.

