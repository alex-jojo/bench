---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Processing Guidelines
1. **Verify prerequisites**: Use `inspect` to confirm all required inputs are available before executing any processing step. Check against both `available_outputs` and `starting_stock`.
2. **Follow dependency chains**: Execute operations in correct sequence (e.g., `form_core`/`treat_core` → `assemble_unit`, `shape_joint` → `assemble_unit`, `assemble_unit` → `tune_unit`/`package_unit`).
3. **Target-specific workflow**: Prioritize steps directly contributing to the target output. Avoid non-essential tools like `calibrate_bench` or `tune_unit` unless required by acceptance rules.
4. **Validate continuously**: After each operation, use `inspect` to confirm progress and match outputs to processing tool requirements.
5. **Acceptance rule alignment**: Validate target output requirements before processing. Choose the path with fewest steps meeting these rules.
6. **Critical error prevention**: Check for missing_processing_prerequisite errors before executing high-cost operations. Never submit until all target dependencies are fulfilled.

## Critical Workflow Steps

1. **Prerequisite Validation**: Before processing, verify all required inputs are available in `available_outputs` using `inspect`. Confirm outputs are explicitly needed by the target's acceptance rules.

2. **Acceptance Rule Compliance**: Complete all outputs specified in the target's acceptance rule before submission. Missing even one output will fail acceptance.

3. **Processing Order**: Follow strict sequential dependencies:
   - Core-forming (`form_core`) and treatment (`treat_core`) must precede assembly (`assemble_unit`)
   - Joint-shaping (`shape_joint`) must precede assembly
   - Assembly must precede tuning (`tune_unit`) and packaging (`package_unit`)
   - Packaging-station output is a critical requirement for product-luma

4. **Submission Tool Selection**: Use `deliver` for product/delivery orders (requires full acceptance rule outputs) and `finish_work_order` only for local orders.

5. **Pre-Submission Check**: Always inspect `available_outputs` and `episode_completed_operations` to ensure all processing steps are complete. Cross-check outputs against acceptance rules before calling `deliver` or `finish_work_order`.

### Key Workflow Patterns
- **Verify starting stock**: Use `inspect` to confirm all required inputs are present in `starting_stock` before processing
- **Direct processing**: Execute target-specific tools immediately when outputs can be achieved in one step (e.g., `form_core` → `treat_core` → `assemble_unit`) 
- **Sequential core validation**: Confirm intermediate outputs (treat_core → form_core → activate_joint → shape_joint → assemble_unit) in order to ensure structural integrity
- **Output verification**: Always use `inspect` after key processing steps to confirm required outputs are available before submission
- **Target-specific submission**: Use `finish_work_order` for local/product targets and `deliver` for delivery orders based on acceptance rules
- **Prioritize required steps**: Minimize calls by focusing on essential operations and avoiding unnecessary exploration

## Critical Workflow Patterns
- **Direct tool mapping**: Use exact tool names matching output specifications (e.g., `calibrate_bench` for `output:calibrate_bench`).
- **Starting_stock first**: Verify pre-existing outputs before processing to avoid redundancy.
- **Dependency sequencing**: Process in component-specific order: `shape_joint` → `treat_core` → `form_core` → `assemble_unit`. Complete foundational components before integration.
- **Timely submission**: Submit immediately after fulfilling target acceptance rules with all required outputs.
- **Validation checks**: Use `inspect` to confirm output availability and completed operations before submission.

### Key Workflow Principles
- **Pre-processed inputs**: Leverage `starting_stock` and completed outputs for subsequent steps.
- **Post-processing verification**: Inspect critical outputs (e.g., after `tune_unit` processing) to ensure success.
- **Submission tool selection**: Use `finish_work_order` for single-output local targets; use `deliver` for product delivery with full acceptance rules.

### Critical Warnings
- DO NOT start processing without verifying `starting_stock`.
- DO NOT skip dependency checks between operations.
- DO NOT submit until all required outputs are confirmed complete.
