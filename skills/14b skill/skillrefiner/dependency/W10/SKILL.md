---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience, with explicit prerequisite verification.

## Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories while strictly verifying prerequisites before execution and cross-checking against acceptance rules before submission.

```
## Reinforced Rules
1. **Prerequisite Inspection First** (Cluster 0/101): Before any processing, inspect starting_stock and available_outputs to identify pre-existing outputs and verify tool input requirements. Only execute operations with all prerequisites satisfied.
2. **Joint Processing Path** (Cluster 2): 
   - If target requires output:shape_joint and output:activate_joint is available, execute shape_joint directly without calibration/core treatment.
   - If output:shape_joint is present, execute calibrate_bench (which requires output:shape_joint) before subsequent steps (Cluster 3).
3. **Critical Sequence for Delivery** (Cluster 1): 
   - form_core → assemble_unit → calibrate_bench → tune_unit → package_unit must all complete successfully before deliver.
   - Reuse starting_stock outputs (e.g., activate_joint, form_core) if they meet tool input requirements.
4. **Mandatory Pre-Submission Verification** (Cluster 100): 
   - Before finish_work_order or deliver, inspect available_outputs and cross-check against target acceptance rules.
   - For deliver, all outputs from form_core, assemble_unit, calibrate_bench, tune_unit, and package_unit must be present.

## Corrected Tool Dependencies
- calibrate_bench requires output:shape_joint (Cluster 3) and assemble_unit/tune_unit (Cluster 103) to be present in available_outputs before execution.
- package_unit requires successful completion of tune_unit.
- tune_unit requires calibrate_bench to be completed first.
```
