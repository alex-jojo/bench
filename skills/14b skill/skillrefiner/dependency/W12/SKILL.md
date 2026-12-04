---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience, with mandatory prerequisite validation.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order, with these critical constraints:
1. Before executing any processing tool, explicitly verify all required inputs are present in available_outputs or starting_stock (Cluster 101)
2. For tune_unit and package_unit, inspect prerequisite dependencies via 'inspect' tool first (Cluster 102)
3. Verify 'package_unit' output is available before finish_work_order for product-orion (Cluster 100)

## Processing Rules
**Direct Target Production**: When the target output matches an operation's produced output (e.g., 'output:treat_core' for 'treat_core'), execute that operation directly only after confirming inputs are available. (Cluster 1)

**Sequential Processing**: For product-orion, execute: 
- form_core → treat_core → assemble_unit → shape_joint → activate_joint → calibrate_bench → tune_unit → package_unit 
in any order that satisfies dependencies, reusing starting_stock outputs where possible. All outputs must be confirmed via inspect before submission. (Cluster 2)

**Minimal Steps**: Prioritize direct tool usage for target outputs when no prior steps are required. Avoid redundant operations not explicitly required by the target acceptance rules. (Cluster 0)