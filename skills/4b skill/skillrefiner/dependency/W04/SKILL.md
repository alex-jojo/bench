name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Execute the exact tool that produces the required output as per acceptance rules
- Perform inspection after each processing step to verify output availability
- Submit immediately when required outputs are confirmed available
- Complete prerequisite operations in the correct order as defined by acceptance rules
- Reuse available starting_stock and previously generated outputs
- End with appropriate submission tool (finish_work_order) when acceptance criteria are met
- Identify the target output from acceptance rules and execute the corresponding tool directly when its output meets the target
- Execute processing steps in the order specified by acceptance rules
- Reuse available outputs from starting_stock and previously completed operations
- Verify all required outputs are present before attempting submission

## Explicit Dependencies
- treat_core → form_core → activate_joint → shape_joint → assemble_unit
- package_unit requires assemble_unit output from previous step

## Guardrails
- Explicitly verify all prerequisite outputs via 'inspect' before processing
- Verify all outputs in acceptance rules before submission
- Check available_outputs for target output before alternative tools