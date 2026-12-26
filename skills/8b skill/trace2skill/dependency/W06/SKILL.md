---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock contains pre-supplied outputs like 'formed core', 'activated joint', and 'treated core'. Execute core treatment before core formation (treat_core → form_core). Follow processing sequence: treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit. Inspect available_outputs after each step to validate intermediate results. Use finish_work_order for product targets after producing 'output:tune_unit'; use deliver only when all delivery acceptance rule outputs are available. Always verify dependencies against starting_stock and target requirements. Confirm outputs match acceptance rules before submission.


## New Section

## Dependency verification checklist
1. Confirm starting_stock contains all pre-supplied outputs
2. Validate prerequisite outputs exist before executing tools (e.g., form_core/treat_core for assembly, shape_joint/activate_joint for tuning)
3. Use inspect tool before critical operations like finish_work_order/deliver
4. Follow documented dependency sequences for complex workflows
5. Check output availability against target acceptance rules before submission

## Learning objective

## Work Order Execution Pattern
1. Read starting_stock and target requirements
2. Apply direct outputs when tools produce required outputs (e.g., treat_core → output:treat_core)
3. Inspect available_outputs after each processing step
4. Core/joint processing sequence: treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit
5. Submit with finish_work_order for local targets or deliver for product orders based on target type

### Starting Stock Verification
Always confirm available_outputs matches trajectory's starting_stock. Example: Pre-available 'activated joint' from starting_stock

### Submission Protocol
Use finish_work_order for product targets requiring named outputs. Use deliver only when all delivery acceptance rule outputs are available