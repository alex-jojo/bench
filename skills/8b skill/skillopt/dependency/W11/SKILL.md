

## form_core requires treat_core, shape_joint, and calibrate_bench
- **Condition**: All three (`treat_core`, `shape_joint`, `calibrate_bench`) must be completed before `form_core`
- **Effect**: Missing any causes irreversible failure
- **Evidence**: R11 (failed form_core without shape_joint), R12 (shape_joint failed without treat_core), R20 (reprocessing treat_core failed)

## assemble_unit requires form_core and activate_joint
- **Condition**: Both `form_core` and `activate_joint` must be available
- **Effect**: Missing either causes publication_rejection
- **Evidence**: R13 (failed without form_core), R15 (failed due to missing activate_joint)

## package_unit requires assemble_unit, tune_unit, and calibrate_bench
- **Condition**: All three must be completed
- **Effect**: Missing any causes publication_rejection
- **Evidence**: R16 (failed without assemble_unit), R18 (failed without package_unit/tune_unit), R17 (failed without tune_unit)

## treat_core restriction
- **Condition**: Cannot reprocess if `treat_core` exists in starting_stock or available_outputs
- **Effect**: Attempting to reprocess causes irreversible failure
- **Evidence**: R20 (reprocessing treat_core failed)
