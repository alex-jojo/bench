---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience with strict verification guardrails.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories while enforcing mandatory prerequisite checks. Follow the public task/tool interface for the current work order.

## Revised Rules
1. **Mandatory Inspection Guardrail**: Before any processing step, use the 'inspect' tool to verify available_outputs and remaining resources. This applies to all operations except inspection and submission tools. (Cluster 103/102/101/100)

2. **Direct Processing with Verification**: If a processing tool's required input is present in starting_stock or available_outputs (confirmed via inspection), execute the tool directly. (Cluster 2)

3. **Critical Output Sequence**: For product-orion delivery, execute shape_joint → calibrate_bench → tune_unit sequentially. Reuse existing outputs from starting_stock when possible. (Cluster 3)

4. **Delivery Acceptance Requirements**: Delivery requires all outputs from form_core, shape_joint, calibrate_bench, tune_unit, assemble_unit, and package_unit. These must be generated in sequence through their respective processing tools. (Cluster 1)

5. **Prerequisite Validation**: 
   - Before 'package_unit', verify output:assemble_unit and all core/treatment outputs are present. 
   - Before calibrate_bench/tune_unit, explicitly check dependencies via inspection. (Cluster 101/102)

6. **No Redundant Processing**: Avoid re-running completed operations. Use inspect to confirm operation completion status before executing new steps. (Cluster 0)