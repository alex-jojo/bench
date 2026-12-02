name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
1. Execute the tool that directly produces the target output per acceptance rules
2. Submit via finish_work_order or deliver when acceptance criteria are met
3. Use inspect before any processing step to verify prerequisites
4. Verify all required outputs are completed before submission
5. Follow processing order dictated by acceptance rules using available_outputs and episode_completed_operations
6. Before attempting package_unit, ensure assemble_unit is completed
7. When target output is producible by single tool, execute it first then inspect and submit