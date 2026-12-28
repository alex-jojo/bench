

## Rule: package_unit requires assemble_unit
If output:assemble_unit is not present, package_unit cannot be executed.

## Rule: tune_unit requires form_core and treat_core
If output:form_core or output:treat_core is missing, tune_unit cannot be executed.

## Rule: delivery requires all outputs
To submit delivery, all required outputs (including package_unit) must be present.

### Rule: Product submission requires all required outputs
If the work_order_target is 'product-solis' or 'product-luma', then:
- The available_outputs must include 'output:assemble_unit' and 'output:package_unit' for product-solis
- The available_outputs must include 'output:form_core' and 'output:treat_core' for product-luma
- The finish_work_order action is only allowed if these outputs are present

### Rule: Assemble_unit requires prerequisite outputs
The assemble_unit action can only be performed if:
- 'output:form_core' is in available_outputs
- 'output:treat_core' is in available_outputs
- 'output:activate_joint' is in available_outputs

### Rule: Prerequisite chain validation
If the required_output is 'output:assemble_unit', then:
- 'output:form_core' must be produced before assemble_unit
- 'output:treat_core' must be produced before assemble_unit
- 'output:activate_joint' must be produced before assemble_unit

If the form_core tool is used, then the shape_joint output must be available. [form_core requires shape_joint]

If the shape_joint tool is used, then the activated_joint output must be available. [shape_joint requires activated_joint]

If the target is a product, use finish_work_order as the submission tool. If the required output is not in the starting stock, perform necessary processing steps to achieve it.
