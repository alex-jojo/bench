

If tune_unit is attempted, form_core and treat_core must be present in available_outputs.

If deliver is attempted, all outputs in the task's acceptance rule (e.g., output:tune_unit) must be present in available_outputs.

If calibrate_bench is attempted, its required inputs (e.g., form_core) must be present in available_outputs.

For any processing tool, all required inputs must be present. If any are missing, the processing fails.

If action:finish_work_order with target:product-vela, then (output:assemble_unit in available_outputs AND output:treat_core in available_outputs AND output:form_core in available_outputs).

If action:finish_work_order with target:assemble_unit, then (output:assemble_unit in available_outputs AND output:form_core in available_outputs AND output:treat_core in available_outputs).
