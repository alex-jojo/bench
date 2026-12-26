---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Validate Submission Method
Check the submission_tool field in the work order. Use deliver for product delivery targets only when explicitly specified (e.g., "deliver" in the submission_tool field).


## Processing Workflow
1. Inspect starting_stock to identify pre-existing outputs
2. Execute operations in this sequence: activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit
3. Verify via inspect that all required outputs (form_core, treat_core, and all station outputs) are available
4. Use deliver only when all delivery acceptance rules are satisfied


## Key Success Patterns

- **Calibration workflow**: Use `calibrate_bench` directly when the target requires a calibrated fixture output, confirming no prior outputs exist.
- **Submission for local targets**: Use `finish_work_order` when the target is a single named output (e.g., `output:calibrate_bench`).
- **Work unit tracking**: Always verify work unit consumption (e.g., `calibrate_bench` consumes exactly 1 work unit) after each operation.


## Workflow Validation
1. Use `inspect` after each critical operation to verify available_outputs matches required dependencies.
2. Before executing `package_unit`, confirm `output:assemble_unit` and `output:tune_unit` exist in available_outputs.
3. Follow dependency chains: `calibrate_bench` → `tune_unit` → `assemble_unit` → `package_unit`.
4. If any prerequisite is missing, halt and complete missing steps before proceeding.

## Pre-Submission Verification
1. Always use the `inspect` tool to confirm all required outputs for the target are available in `available_outputs` before submission.
2. Cross-check `episode_completed_operations` with the target's acceptance rules to identify missing dependencies.
3. Prioritize processing steps that directly contribute to the final product acceptance criteria (e.g., `assemble_unit`, `package_unit`).


## Critical Workflow Guidelines

### Verify Prerequisites with Inspection
Always use the `inspect` tool to confirm required inputs for any processing step before execution. Check tool descriptions and `available_outputs` to identify dependencies. This prevents "missing_processing_prerequisite" errors and wasted resources.

### Target-Driven Execution
Map the final target to its dependencies and execute only necessary steps in the correct order. Focus on steps explicitly required by the target's acceptance rules. For simple targets, execute the direct tool that produces the required output (e.g., `shape_joint` for `output:shape_joint`) without intermediaries.

### Avoid Redundant Processing
Check `starting_stock` and `available_outputs` to reuse existing outputs. Skip steps already present or not required by the target. Do not assume dependencies between unrelated operations.

### Validation Checkpoints
- After each processing step, use `inspect` to confirm outputs match expectations
- Before submission, verify all required deliverables are present in `available_outputs`
- If `starting_stock` contains required outputs, skip redundant processing steps


## Acceptance Rule Mapping

- product-solis requires: `output:assemble_unit`, `output:package_unit`, `output:tune_unit`, `output:treat_core`
- product-luma requires: `output:assemble_unit`, `output:package_unit`
- Verify all required outputs are present before calling `finish_work_order`.

## Critical Workflow Rules

1. **Core Treatment First**: Always run `treat_core` before `form_core` to satisfy input dependencies.
2. **Direct Joint Activation**: Use `activate_joint` directly if no intermediate shaping is required.
3. **Validate Before Submit**: Use `inspect` to confirm outputs meet target requirements before calling `finish_work_order`.

## Submission and Verification Steps

1. After completing required processing, run `inspect` to confirm target output is available
2. Use `finish_work_order` with the exact target output name specified in the work order
3. Avoid submitting before verifying output existence to prevent task failure
4. Monitor work_units consumption: each processing step reduces available resources. Prioritize steps that achieve the target with minimal resource expenditure.

## Product-Specific Assembly Workflows

### Product-Luma Assembly Workflow
Follow this exact sequence for product-luma targets:
1. Execute `treat_core` (output: treated core)
2. Execute `form_core` (output: formed core)
3. Execute `activate_joint` (output: activated joint)
4. Execute `shape_joint` (output: shaped joint)
5. Execute `assemble_unit` (output: assembly-station)
6. Submit with `finish_work_order` tool after all outputs are validated.

## Execution Checklist

- [ ] Verify starting_stock contains required base materials
- [ ] Use `inspect` after each processing step to confirm output availability
- [ ] Follow sequential dependencies (e.g., treat_core → form_core)
- [ ] Submit via `finish_work_order` only when all target outputs are validated