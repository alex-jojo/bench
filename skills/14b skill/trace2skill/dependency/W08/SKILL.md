---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Prerequisite Verification
Before using any processing tool:
1. Execute `inspect` to read available_outputs
2. Cross-reference required inputs for the target tool
3. Ensure all prerequisites are met before proceeding

## Critical Workflow Steps
1. **Pre-Execution Inspection**: Use `inspect` to verify available outputs and completed operations before executing high-cost tools (e.g., `shape_joint`, `assemble_unit`).
2. **Prerequisite Validation**: Explicitly confirm each tool's input requirements match available outputs. Example: `shape_joint` may require `output:activate_joint` and `output:calibrate_bench`.
3. **Avoid Assumptions**: Do not assume outputs like `output:treat_core` automatically satisfy downstream tool requirements. Cross-check against tool documentation.
4. **Inspect after each operation** to validate prerequisites using the `inspect` tool before proceeding.
5. **Prioritize required outputs** explicitly stated in the target, ensuring all dependencies are completed first.

## Holistic Workflow Planning
1. Start by inspecting initial starting_stock
2. Create a dependency graph from target requirements backward to available resources
3. Execute processing steps in order of dependency fulfillment
4. Use inspection to infer minimal processing sequences, eliminating unnecessary steps that consume work units and calls.


## Learning objective

## Key Strategies
- **Resolve prerequisites first**: Process in dependency order: form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver
- **Leverage starting_stock**: Inspect initial outputs to skip redundant steps (e.g., reuse output:activate_joint, output:form_core)
- **Validate before submission**: Use `inspect` to confirm all required outputs are present and valid
- **Minimize calls**: Execute only necessary operations; avoid exploratory steps

## Key Strategies

## Validation Checkpoints
1. Use `inspect` to verify available_outputs matches acceptance rules
2. Confirm linear dependency chain completion: form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit
3. Cross-reference starting_stock with target requirements to avoid redundant processing

## Validation Checkpoints

## Optimization Rules
- Prioritize missing outputs: Identify gaps between starting_stock and target requirements
- Submit immediately when all criteria are met using `finish_work_order` for local targets or `deliver` for product-level acceptance
- Conserve work units by skipping steps with pre-existing outputs

## Optimization Rules

## Critical Failure Prevention
- DO NOT submit without first inspecting available_outputs
- DO NOT assume outputs are complete if steps < minimum_total_calls
- DO NOT skip inspection after shaping, forming, or calibrating components
- DO NOT execute high-risk operations (e.g., tune_unit) without verifying all prerequisites are explicitly met