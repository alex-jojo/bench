

assemble_unit requires form_core and activate_joint
If form_core and activate_joint are not present in available_outputs, then assemble_unit processing is invalid.

package_unit requires assemble_unit and treat_core
If assemble_unit and treat_core are not present in available_outputs, then package_unit processing is invalid.

deliver requires all outputs in acceptance rule to be present.

if required_output is output:deliver and starting_stock contains output:activate_joint and output:treat_core, then execute form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit, and deliver
