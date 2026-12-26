name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced Rules
- Check starting_stock for required outputs before executing new processing steps
- Always inspect available outputs and resources before proceeding with new processing steps
- Use 'inspect' as the first action in any work order to verify initial available_outputs and remaining resources
- Only perform necessary processing operations as dictated by acceptance rules
- Reuse available outputs from starting stock and previously completed steps where applicable

## Guardrails
- Explicitly check all acceptance rules for the target output before executing any processing step
- Verify that all required outputs from acceptance rules are present before attempting submission or finish_work_order
- If starting_stock contains the output required by the target acceptance criteria, that output may be used directly without requiring processing steps