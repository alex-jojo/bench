# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

- Explicitly verify tool prerequisites via `inspect` before execution
- Map required outputs to dependencies using task documentation and inspection data
- Specifically infer when operations like `treat_core` require no prerequisites
- Recognize direct dependencies between core outputs: `form_core` requires `treat_core` as a prerequisite
- Use `finish_work_order` for local targets like `output:form_core` when the target is explicitly stated
- Verify the target output requirement first: use `finish_work_order` for single named outputs (e.g., "output:activate_joint")
- Always inspect output availability before submission to validate completion
- Inspect starting_stock and episode_completed_operations to identify available prerequisites
- For local targets: Process required outputs directly using available inputs (e.g., `shape_joint` from `activate_joint`)
- Use the exact tool matching the target type: local orders use `finish_work_order`, product orders require `deliver`
- Avoid redundant operations that scrap the workpiece
- Always inspect starting_stock first to identify pre-existing outputs and avoid redundant processing steps


## Validation Checkpoints
- Always inspect available outputs before critical operations.
- Reference [workflow-patterns.md](references/workflow-patterns.md) for target-specific dependencies.


## Critical Workflow Steps

1. **Verify prerequisites first**: Use `inspect` to confirm tool requirements (e.g., `shape_joint` depends on `activate_joint`).
2. **Prioritize target dependencies**: Only process steps required by the target output (e.g., skip `form_core` if `treat_core` exists).
3. **Reuse pre-existing outputs**: Check `starting_stock` and `available_outputs` before initiating new processing.
4. **Avoid irrelevant operations**: Exclude steps not contributing to the target (e.g., skip `calibrate_bench` unless required).
5. **Validate full sequence**: Cross-reference tool specs and inspection data to confirm input availability.
6. **Post-critical inspection**: Run `inspect` after key operations (e.g., `form_core`, `activate_joint`) to verify outputs.

### Core Processing Sequence

### Core Processing Sequence
1. Execute `treat_core` first to generate `output:treat_core` (can be processed directly from stock if available)
2. Follow with `form_core` to produce `output:form_core`
3. Verify both outputs are available before proceeding to assembly
4. If `output:treat_core` is missing from starting_stock, process it directly without intermediate steps

## Joint Component Workflow

### Joint Component Workflow
1. Run `activate_joint` to create `output:activate_joint`
2. Execute `shape_joint` to generate `output:shape_joint`
3. Ensure both joint outputs are available before calling `assemble_unit`
4. Use `finish_work_order` for single-output targets like `output:activate_joint`

## Verified Processing Sequence

### Verified Processing Sequence
Follow this validated order to generate required outputs: `form_core` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`. After each step, inspect `available_outputs` to confirm dependencies are satisfied before proceeding.

## Submission Validation

### Submission Validation
1. After completing required processing, use the `inspect` tool to confirm outputs in `available_outputs`
2. For local orders requiring specific named outputs, use `finish_work_order` with the validated output
3. Always verify `terminal.correct_submission` status after submission
4. Before using `finish_work_order` or `deliver`, inspect `available_outputs` to confirm the target output exists

### Submission Protocol
Use the `deliver` tool only when all required outputs are present in `available_outputs`, as confirmed by inspection. This ensures compliance with product acceptance rules.

## File references/workflow-patterns.md

---
name: workflow-patterns
description: Target-specific processing dependencies
---

# Workflow Patterns for Key Outputs

## package_unit
**Required prerequisites:**
- `output:tune_unit`
- `output:assemble_unit`

## assemble_unit
**Required prerequisites:**
- `output:form_core`
- `output:treat_core`

## tune_unit
**Required prerequisites:**
- `output:shape_joint`
- `output:activate_joint`

**Note:** Always confirm these dependencies via `inspect` before execution.

