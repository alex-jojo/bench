name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Reinforced rules
- 'Select the processing tool that directly produces the work order's target output' (only when all prerequisites are verified via 'inspect')
- 'Reuse starting_stock outputs without reprocessing when they satisfy acceptance rules' (only after confirming via 'inspect')
- 'Execute required processing steps in the order dictated by acceptance criteria'
- 'Use 'inspect' to verify available outputs and remaining resources before proceeding'

## Guardrails
- Always call 'inspect' after each processing step to verify prerequisites
- Always inspect target's acceptance rules before attempting delivery or finish_work_order
- Never assume prerequisites are automatically satisfied without explicit verification