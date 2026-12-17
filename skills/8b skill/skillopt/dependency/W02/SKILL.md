

## Product Acceptance Rule
To submit a product, all outputs in the required_output list must be completed. For product-luma, this includes: output:assemble_unit, output:package_unit, output:calibrate_bench, output:form_core, output:treat_core. Missing any of these causes publication_rejected.

## Assemble Unit Prerequisite
The assemble_unit tool requires both output:form_core and output:treat_core to be completed before execution. Missing either prerequisite causes missing_processing_prerequisite.

## Dependency: assemble_unit
- **Required inputs**: output:calibrate_bench
- **Produced output**: output:assemble_unit
- **Acceptance condition**: Must have completed `calibrate_bench` before executing `assemble_unit`.

## form_core dependency
- **requires**: output:shape_joint and output:calibrate_bench
- **produces**: output:form_core
- **acceptance**: both inputs must be available before execution
