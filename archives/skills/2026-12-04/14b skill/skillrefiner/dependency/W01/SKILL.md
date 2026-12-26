---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience, with mandatory prerequisite validation.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order, with mandatory inspection of available_outputs before any processing operation.

## Rules
1. **Target-specific processing**: Each target output requires its corresponding processing step (e.g., output:X can only be produced by tool:X) and must be confirmed via inspection before submission. When the target output matches a single-tool processing step (e.g., output:activate_joint or output:shape_joint), execute the corresponding tool directly only if the required input is explicitly available in starting_stock or via prior processing.

2. **Dependency sequencing**: Execute operations in a dependency-respecting sequence (e.g., form_core before assemble_unit). assemble_unit requires form_core (either in starting_stock or produced by form_core processing) to be completed before execution. tune_unit requires package_unit to be completed first.

3. **Prerequisite validation**: Before executing any processing operation, inspect available_outputs to verify all required inputs are present. This applies to all operations, including direct tool applications (e.g., activate_joint, shape_joint).

4. **Acceptance verification**: Submit via finish_work_order only after inspecting and confirming all required outputs for the target product/delivery (e.g., package_unit for delivery) are present in available_outputs, even if intermediate steps appear complete.

5. **Resource efficiency**: Reuse available outputs from starting_stock to skip redundant steps. Avoid repeating completed operations, as this scraps the workpiece.