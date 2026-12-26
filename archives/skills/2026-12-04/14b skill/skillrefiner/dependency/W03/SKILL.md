---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience, with mandatory verification steps to prevent irreversible failures.

## Workflow dependency skill

### Learning objective
Infer reusable processing and acceptance rules from work-order histories while strictly verifying prerequisites through inspection before all critical operations.

## Mandatory Rules
1. **Pre-Processing Inspection** (Cluster 101/102): Before any processing step, use `inspect` to verify all input prerequisites are met. This applies to all operations, including form_core, shape_joint, tune_unit, assemble_unit, package_unit, and deliver.
2. **Target-Centric Execution** (Cluster 0/1): Inspect starting_stock first to identify pre-existing outputs. Execute only the processing step directly producing the required output (e.g., treat_core for output:treat_core). Submit immediately after completing necessary processing.
3. **Product-Specific Sequences** (Cluster 3): For product-luma targets, follow [activate_joint → shape_joint → assemble_unit] sequence. Reuse pre-existing form_core/treat_core if available. Calibrate_bench must be completed before assemble_unit if missing from starting_stock.
4. **Pre-Submission Verification** (Cluster 100): Before finish_work_order/deliver, inspect to confirm all required_outputs_total are present and product-specific acceptance criteria are satisfied.

## Reinforced Behaviors
- Confirm activate_joint availability before submission (Cluster 2)
- Avoid intermediate steps when direct processing suffices (Cluster 1)
- Sequence assemble_unit after joint activation/shaping (Cluster 3)