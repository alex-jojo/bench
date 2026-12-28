

The processing sequence must follow: form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit.

### Rule: Tune_unit requires form_core and shape_joint
If output:form_core and output:shape_joint are present, then tune_unit can be executed. Otherwise, missing_processing_prerequisite is triggered.

### Rule: Package_unit requires form_core and assemble_unit
If output:form_core and output:assemble_unit are present, then package_unit can be executed. Otherwise, missing_processing_prerequisite is triggered.

### Rule: Deliver requires all outputs in acceptance rule
If the workpiece meets all outputs specified in the task's acceptance rule, then deliver can be executed. Otherwise, publication_rejected is triggered.

form_core requires output:calibrate_bench and output:activate_joint as prerequisites. If either is missing, the operation fails with irrecoverable error.

shape_joint requires output:assemble_unit and output:form_core as prerequisites. If either is missing, the operation fails with irrecoverable error.
