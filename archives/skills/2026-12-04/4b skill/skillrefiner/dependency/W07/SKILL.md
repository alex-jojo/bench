name: workflow-dependency

description: Complete work orders using dependencies learned from the current instance's recorded experience.


# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Reinforce
- Check available_outputs and starting_stock to identify prerequisite inputs
- Execute required processing tools when their inputs are available (either in starting_stock or from previous processing)
- Complete the work order via finish_work_order when target outputs are achieved
- Use the exact tool that generates the required output when it matches the work order's target
- Execute required processing steps in validated sequences that satisfy acceptance rules
- Reuse available outputs where they meet prerequisite requirements
- Follow validated processing sequences that satisfy acceptance criteria as confirmed in successful traces, ensuring all required outputs are generated in the correct order without skipping prerequisites

### Soften
- Attempting processing steps without verifying prerequisite availability
- Overlooking dependency chains requiring sequential processing completion
- Assuming all required inputs are available without verifying through the inspect tool
- Not checking acceptance rules for product orders before submission
- Assuming that the presence of listed outputs in available_outputs automatically satisfies all acceptance criteria for a processing step
- Assuming optional steps (like package_unit or tune_unit) are part of acceptance criteria when they are not

### Guardrails
- Before executing any processing tool, explicitly check that all required inputs from its acceptance rules are present in available_outputs
- Before processing package_unit, explicitly verify all outputs in its acceptance rule (including treat_core) are present in available_outputs
- Before submission, verify all outputs in the target acceptance rule are present in available_outputs