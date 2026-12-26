name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Rules
- Execute necessary processing steps in the correct order as inferred from acceptance rules
- Check available_outputs after each processing step to confirm intermediate results
- Use finish_work_order immediately when the target output is available for submission
- Check if the work order's target output is directly producible by a single tool's producible output
- Include calibrate_bench as a necessary step before finish_work_order in all cases where the product requires calibration outputs
- Execute required processing steps in the order specified by acceptance rules
- Reuse available starting_stock outputs when they satisfy acceptance criteria
- Add guardrail: 'If the output of this tool is already present in available_outputs (from starting_stock or previous processing), this tool cannot be used.'
- Add guardrail: 'tune_unit must be executed when assemble_unit, shape_joint, and activate_joint are completed, even if no explicit prerequisite is listed in the acceptance rules'
- Add guardrail: 'calibrate_bench requires the calibrated_fixture output from calibrate_bench itself (to prevent circular dependency) and explicitly states that package_unit and tune_unit are required for product acceptance'