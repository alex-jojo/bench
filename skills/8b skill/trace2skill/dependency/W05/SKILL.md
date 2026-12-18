---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Checks

1. **Verify prerequisites**: Before executing any tool, confirm all required inputs are available via `inspect` or starting stock. Validate prerequisite sequences (e.g. treat_core requires form_core) and missing outputs (e.g. calibrate_bench).
2. **Follow acceptance rules**: For product/delivery orders, ensure all outputs in the target's acceptance rule are completed before submission. Mandatory outputs like `package_unit` must be verified.
3. **Use `inspect` proactively**: Check `available_outputs` and `episode_completed_operations` after each step to validate progress and track dependencies.
4. **Optimize resource usage**: Avoid redundant operations not required by the target's acceptance rule. Prioritize steps directly contributing to the final deliverable.
5. **Avoid premature submission**: Only use `deliver`/`finish_work_order` when all required outputs are confirmed complete.

## Key Strategies

### Prioritize Required Outputs
Identify and process all outputs explicitly needed by the target deliverable (e.g., `form_core`, `treat_core`). Use starting_stock like `activate_joint` and `treat_core` directly when they meet acceptance rules to avoid redundant processing.

### Sequential Processing
Execute operations in dependency order: `form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit`. Ensure prerequisites are met before critical steps like `tune_unit`.

### Output Verification
Confirm all required outputs are available via `inspect` before submission. Validate intermediate outputs (e.g., `form_core`, `treat_core`) after critical processing steps. Use task-specific submission tools (`finish_work_order`) aligned with acceptance rules.

### Resource Efficiency
Optimize call efficiency by leveraging starting_stock and minimizing redundant operations. Monitor work unit usage throughout processing to avoid premature exhaustion.

### Direct Processing Recognition
Identify when a target output can be produced directly by a single tool. Check if the required output is already in starting_stock or can be created with one processing step.

### Validation Steps
Always inspect available_outputs after producing critical outputs like treated_core. Confirm all required outputs are present before submission.

## Dependency Checklist
1. Read starting_stock and target requirements
2. Apply learned dependencies in execution order
3. Verify outputs match acceptance rules before submission

## Core Component Prioritization
Prioritize core components like treated_core and formed_core from starting_stock early to satisfy dependencies. Avoid unrelated tools like activate_joint or shape_joint when calibrate_bench is the goal. Use inspect to confirm all prerequisite outputs exist before attempting calibrate_bench. Never submit until all required outputs are confirmed complete.
