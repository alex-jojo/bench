---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Validation Checkpoints
- Before executing `package_unit`: Confirm presence of both `assemble_unit` and `tune_unit` outputs
- After core-forming: Verify `treat_core` output is completed before proceeding
- Use `inspect` after every 3 steps to validate progress against target requirements
- Before calling `deliver`, execute `inspect` to confirm `new_required_outputs_completed` equals `new_required_outputs_total`
- If any output is missing, resume processing to complete it before submission


## Submission Protocols
- Use `finish_work_order` immediately after producing required outputs for local targets
- Use `deliver` only after `package_unit` completes (producing packaging-station output) and all preceding steps are successful
- Always verify `available_outputs` before submission using `inspect`
- For product-nova, confirm `output:package_unit` and `output:tune_unit` are present before delivery
- Submit via `finish_work_order` only when inspection confirms completeness


## Critical Processing Sequences

### Product-Nova Sequence
Follow this exact order for product-nova: `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit` (required for deliver). Each step's output is required for the next.

### Product-Luma Sequence
For product-luma targets, follow this sequence: `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`. Execute minimal required tools (e.g., `shape_joint` with `output:activate_joint` input) without intermediate steps.


## Starting Stock Verification
Always inspect starting_stock first to confirm pre-supplied outputs like `output:treat_core`, `output:form_core`, and `output:activate_joint` before initiating processing.


## Critical Workflow Checks

1. **Prerequisite Validation**: Always use the `inspect` tool before executing any processing step to confirm required inputs are available (e.g., verify `output:treat_core` exists before `form_core`, and `output:assemble_unit` before `tune_unit`). This ensures compliance with the rule that "each processing tool requires all of its inputs."

2. **Redundancy Elimination**: Skip operations not required by the target (e.g., avoid `calibrate_bench` if `output:activate_joint` is already present). Focus only on operations directly contributing to the target output.

3. **Efficiency Planning**: Structure steps to meet the minimum call requirement by eliminating non-contributory operations. Plan sequences to minimize total calls and work unit consumption.

4. **Dependency Mapping**: Map required dependencies for target outputs using tool descriptions and acceptance rules. Execute operations in prerequisite order (e.g., `assemble_unit` must complete before `tune_unit`).

5. **Step Tracking**: Monitor terminal diagnostics for required total calls and ensure completion before submission. Cross-reference tool inputs/outputs with available_outputs after each step to prevent invalid operations.

6. **Immediate Submission**: Submit immediately when all required outputs are available to avoid wasting work units.
