# Calibrated Fixture Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-generation of the calibrated fixture output (output:calibrate_bench) using preprocessed components in starting_stock.

## Possible Strategies
Based on dependency-w08-r06, execute shape_joint → assemble_unit → calibrate_bench sequence. However, since starting_stock already contains shaped joint output, focus on completing assemble_unit before calibrate_bench as required by dependency-w08-r15.

## Retrieved Lessons
- dependency-w08-r06: Confirmed that calibrate_bench requires prior completion of shape_joint and assemble_unit in this instance.
- dependency-w08-r15: Established that assemble_unit must be completed before calibrate_bench to avoid missing_processing_prerequisite errors.

## Execution Checklist
1. Verify availability of shaped joint output (already present in starting_stock)
2. Execute assemble_unit operation (not present in starting_stock)
3. Verify availability of assemble_unit output
4. Execute calibrate_bench operation
5. Verify availability of calibrate_bench output
6. Submit using finish_work_order

## Cautions
- Ensure assemble_unit is completed before calibrate_bench despite tool descriptions not explicitly stating this dependency
- Verify no additional prerequisites exist for calibrate_bench beyond what is explicitly observed
- Respect single-use processing constraint to avoid scrapping the workpiece
- Starting_stock components (formed core, treated core) are not required for calibration in this instance

Current observations and environment feedback always override this skill.