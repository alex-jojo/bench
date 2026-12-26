# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Follow the public task/tool interface strictly, with emphasis on prerequisite verification and target-specific dependency resolution. Always use the `inspect` tool first to verify available outputs and prerequisites before executing any processing step. Only perform processing steps explicitly required by the target output's acceptance rules. Submit the work order immediately via `finish_work_order` when the target output is available, avoiding unnecessary intermediate steps.


## Verification Steps
1. Inspect starting_stock to identify pre-supplied outputs (e.g., `output:treat_core`, `output:form_core`, `output:activate_joint`)
2. Confirm all required outputs for the target (delivery or local order) are either present in starting_stock or producible through available tools
3. Validate outputs after each step using `inspect`
4. Ensure final state matches delivery acceptance rules before submission


## Work Unit Tracking
Each processing operation consumes exactly 1 work unit. Monitor remaining work units to avoid invalid operations when resources are depleted.


## Resource Efficiency
- Count total calls and work_units_spent after each operation
- Submit via `deliver` only when all required outputs are confirmed and no work units remain unused
- Avoid repeating completed operations (causes permanent scrapping)


## Submission Rules
- Use `finish_work_order` for local/product targets when the target output is available
- Use `deliver` for product/delivery orders only when all required outputs are present in available_outputs
- Validate submission conditions with `inspect` before finalizing


## Critical Processing Sequence
Execute operations in this general order when required: `treat_core` → `form_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`. For product-vela, use: `form_core` → `calibrate_bench` → `finish_work_order`. Each step must complete successfully before proceeding. Verify each step's output is available before proceeding.


## Direct Production Pattern
When target output matches a single tool's production (e.g., `activate_joint` → `output:activate_joint`), execute that tool directly without intermediate steps. Confirm availability through inspection before submission.


## Critical Workflow Steps

1. **Inspect Before Execution**: Use the `inspect` tool first to verify available_outputs, episode_completed_operations, and starting_stock. This prevents redundant operations (e.g., skipping `form_core` if `output:treat_core` exists) and ensures prerequisites are met for high-cost steps like `package_unit`.

2. **Validate Dependency Chains**: Explicitly map required outputs for target deliverables. Example: `package_unit` requires `tune_unit` + `assemble_unit`; ensure these are completed before final steps.

3. **Plan Minimal Sequences**: Use inspection data to identify only the operations needed for the target. Avoid unnecessary steps like calibrating benches or activating joints when outputs are already present.

4. **Prioritize Critical Path Steps**: Execute packaging (`package_unit`) before delivery, even if later steps like tuning appear complete. Never assume partial completion satisfies acceptance rules.


## New Section

1. **Verify prerequisites first**: Always use the `inspect` tool to confirm required inputs for any processing step before executing it.
2. **Check output sufficiency**: Never assume available outputs meet a target's requirements without explicit verification via `inspect`.
3. **Target-specific focus**: Prioritize prerequisites directly linked to your current target output (e.g., `output:assemble_unit`), not unrelated steps.

[View detailed prerequisite verification checklist →](references/prerequisite-checklist.md)

## File references/prerequisite-checklist.md

---
name: prerequisite-checklist
description: Step-by-step guide to verifying processing prerequisites
---

# Prerequisite Verification Checklist

## Before any processing step:
1. Use `inspect` to read `available_outputs` and `episode_completed_operations`
2. Cross-reference required inputs for your target operation (e.g., `assemble_unit`)
3. Confirm all required inputs exist in `available_outputs` or can be generated from starting_stock
4. If missing, complete prerequisite steps first (e.g., `form_core` before `assemble_unit`)
5. Avoid assuming outputs from unrelated operations (e.g., `calibrate_bench`) are sufficient
6. Focus only on inputs explicitly required by your current target output

