---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Key Workflow Principles

1. **Direct Targeting**: Identify exact required outputs from the task target and use corresponding tools without unnecessary intermediate steps.
2. **Leverage Starting Stock**: Inspect `starting_stock` first to reuse existing outputs (e.g., `output:treat_core`, `output:activate_joint`) and avoid redundant processing.
3. **Sequential Dependency Fulfillment**: Execute operations in logical chains where outputs enable subsequent steps (e.g., `form_core` → `treat_core` → `assemble_unit`, or `shape_joint`/`activate_joint` → `assemble_unit` → `tune_unit`). Verify each output via `available_outputs` before proceeding.
4. **Pre-Submission Verification**: Use `inspect` to confirm all required outputs (e.g., 7 distinct outputs for product-nova) are present in `available_outputs` before calling `finish_work_order` or `deliver`.
5. **Resource Efficiency**: Complete required processing in a single pass without revisiting completed steps or redundant inspections.


## Prerequisite Verification & Dependency Chains

- Before executing any processing tool, explicitly verify required inputs using inspection or logical inference from task rules
- Sequence operations based on acceptance rules, not arbitrary order. Example dependencies:
  - `form_core` and `calibrate_bench` must precede `assemble_unit`
  - `shape_joint` and `activate_joint` must precede `assemble_unit`
  - `treat_core` → `form_core` → `assemble_unit` → `tune_unit` → `package_unit`
- Use `inspect` to confirm `available_outputs` and `episode_completed_operations` before proceeding


## Validation Checkpoints & Inspection Practices

1. After inspecting `starting_stock`, cross-reference with the target deliverable
2. Before each processing step, confirm no prerequisite outputs are missing
3. After critical steps (e.g., `form_core`, `assemble_unit`), use `inspect` to verify output availability
4. Avoid redundant checks that do not advance the workflow


## Submission & Delivery Protocol
- Do not call `finish_work_order` or `deliver` until all required outputs are explicitly confirmed via inspection.
- Before `deliver`, run `inspect` to:
  - Confirm `output:package_unit` exists in `available_outputs`
  - Validate all product acceptance rules are satisfied
  - Check `episode_completed_operations` for processing sequence verification
- Follow order-dependent sequences: assembly → tuning → packaging → delivery


## Product-Specific Critical Paths
- **product-nova**: `form_core` → `treat_core` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit`/`package_unit`
- **product-luma**: `form_core` → `treat_core` → `shape_joint` → `calibrate_bench`
- Always sequence steps to satisfy dependencies before final submission
