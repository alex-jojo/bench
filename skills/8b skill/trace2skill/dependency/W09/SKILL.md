---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Verifying Prerequisites
Before executing any processing tool, cross-reference its required inputs with available_outputs from starting_stock and previous operations. Validate that all dependencies (e.g., `output:calibrate_bench` for `form_core`) are present before invocation.

## Critical Workflow Checks
- Verify all tool requirements against available_outputs before execution
- Prioritize calibration steps (`calibrate_bench`) early in the workflow
- Track implicit dependencies (e.g., calibrated fixture for `tune_unit`)
- Use `inspect` to validate completed operations before dependent steps

### Core Workflow Principles
1. **Direct Tool Mapping**: Prioritize tools whose descriptions explicitly match target outputs (e.g., `activate_joint` → `output:activate_joint`).
2. **Input Validation**: Always inspect starting_stock first to confirm available inputs and verify dependencies are completed before initiating operations.
3. **Post-Action Verification**: After critical steps (e.g., `form_core`, `shape_joint`, `treat_core`), use `inspect` to confirm output availability and ensure prerequisites are met.
4. **Optimal Submission**: Submit using `finish_work_order` for local outputs or `deliver` for product orders immediately after achieving the target output, ensuring all acceptance rule outputs are completed.

### Workflow Strategy
1. **Foundational First**: Always form the core (`form_core`) and shape joints (`shape_joint`) first to establish required inputs for downstream operations. Calibrate fixtures (`calibrate_bench`) early to ensure precision.
2. **Sequential Dependencies**: Process in this order: `form_core` → `shape_joint` → `activate_joint` → `treat_core` → `assemble_unit` → `tune_unit` → `package_unit`. Verify each output via `inspect` before proceeding.
3. **Starting Stock Optimization**: Assess `starting_stock` and `available_outputs` first to avoid redundant processing. Prioritize required outputs like `tune_unit` to minimize steps.
4. **Dependency Checks**: After each operation, use `inspect` to confirm outputs match expected inputs for next steps. Never skip validation even if inputs appear available.
5. **Final Validation**: Before delivery, ensure all acceptance rule outputs are present via `inspect`. Submit immediately after completing all criteria to minimize calls.

## Critical Pre-Submission Checks
1. Verify all required outputs are completed via `inspect`
2. Confirm no starting_stock items were unnecessarily reprocessed
3. Systematically log progress against acceptance rules
4. Cross-check completed outputs against target's acceptance rule
5. Track completed outputs against required counts to prevent premature submission
6. Use explicitly designated submission tools (e.g., `finish_work_order` for local targets, `deliver` for product delivery)
