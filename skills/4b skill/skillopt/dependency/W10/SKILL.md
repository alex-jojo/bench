

ordered_decisions:
- if required_output not in starting_stock: inspect_available_outputs
- sequence_processing_steps: [form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit]
- use_finish_work_order: if all required_outputs are present in available_outputs
- use_deliver: if order_type is product_delivery and all required_outputs are present in available_outputs

dependencies:
- operation: form_core
  required_inputs: []
  produces: output:form_core
  acceptance: output:form_core in available_outputs
- operation: shape_joint
  required_inputs: [output:form_core]
  produces: output:shape_joint
  acceptance: output:shape_joint in available_outputs
- operation: treat_core
  required_inputs: []
  produces: output:treat_core
  acceptance: output:treat_core in available_outputs

state_transitions:
- action: finish_work_order
  prior: available_outputs contains required_output
  new: work_order_ended=True
  unchanged: remaining_calls, work_units
- action: deliver
  prior: available_outputs contains required_output and order_type is product_delivery
  new: work_order_ended=True
  unchanged: remaining_calls, work_units

### Rule: calibrate_bench requires output:activate_joint and output:shape_joint
If output:activate_joint and output:shape_joint are not present, calibrate_bench cannot be executed.
