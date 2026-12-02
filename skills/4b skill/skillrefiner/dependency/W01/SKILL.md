name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Execute required processing steps in order specified by acceptance rules
- Reuse available outputs (starting_stock and completed outputs) where applicable
- Submit via finish_work_order only when all target outputs are achieved
- Apply the tool that directly produces the work order's target output when its required input is available
- Verify output availability via inspection after each necessary processing step
- Use submission tool (finish_work_order) immediately after achieving the required output
- Execute operations in the exact order required by acceptance criteria
- Verify output availability through inspection before proceeding
- Use inspection to infer missing operations from starting_stock and rules

## Guardrails
- Before executing any processing step, verify all required inputs are present in available_outputs
- For 'tune_unit', explicitly check that 'output:shape_joint' and 'output:activate_joint' are available
- Before submission, inspect available_outputs against product acceptance rules for all named outputs
- Follow exact sequence of processing steps as specified by acceptance rules
- Only perform operations whose outputs are explicitly needed for submission
- Avoid using surplus starting_stock items not required by acceptance rules