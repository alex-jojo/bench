---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience, with mandatory prerequisite validation.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order, with mandatory prerequisite checks before any processing.

```
Key Rules:
1. Direct Execution: If the target output is producible by a single processing tool and absent from starting_stock, execute that tool directly without intermediate steps (Cluster 1).
2. Prerequisite Validation: Before executing any processing tool, use the 'inspect' tool to confirm all required inputs are present in available_outputs and prerequisites are complete (Clusters 101/102/100).
3. Sequential Processing: For product/delivery orders, complete form_core and shape_joint before assemble_unit; execute calibrate_bench and tune_unit after assembly but before delivery (Cluster 2).
4. Output Verification: Submit via finish_work_order only after inspection confirms all required outputs are available and prerequisites are satisfied (Cluster 0).
5. Resource Efficiency: Reuse starting_stock components when valid, but do not assume they satisfy all prerequisites (Cluster 2).
```
