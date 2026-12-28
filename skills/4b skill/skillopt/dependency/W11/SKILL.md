

if target is 'product delivery' and required_output_in_acceptance_rule: sequential_tool_dependency_order(activate_joint, shape_joint, calibrate_bench, form_core, assemble_unit, package_unit, deliver)

Ordered decisions: 
- package_unit can only be executed if assemble_unit and form_core are completed (precedence: assemble_unit > form_core)
- treat_core: once completed, disallow reprocessing
- tune_unit requires form_core and assemble_unit to be completed (precedence: form_core > assemble_unit)

Dependencies: 
- package_unit requires: assemble_unit (output:assemble_unit), form_core (output:form_core)
- tune_unit requires: form_core (output:form_core), assemble_unit (output:assemble_unit)
- treat_core: once completed, disallow reprocessing

if target is 'local order' and required_output_in_acceptance_rule: submission_tool_matches_target_type(finish_work_order)
