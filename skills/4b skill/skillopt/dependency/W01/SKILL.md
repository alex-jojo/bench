

## Rule: Tune_unit requires assemble_unit
If output:assemble_unit is not present in available_outputs, then tune_unit processing is invalid.

## Rule: Delivery requires complete output set
If output:assemble_unit, output:form_core, output:treat_core, output:shape_joint, output:calibrate_bench, output:tune_unit are not all present, then deliver submission is invalid.

form_core requires output:activate_joint and output:calibrate_bench to be available before execution.

shape_joint requires output:treat_core and output:form_core to be available before execution.

If form_core is called without output:activate_joint or output:calibrate_bench, it results in irreversible failure.

If shape_joint is called without output:treat_core or output:form_core, it results in irreversible failure.

if all_required_outputs_in_available_outputs:
  call_finish_work_order()
  if submission_tool in tools:
    execute(submission_tool)
  else:
    fail_order()
