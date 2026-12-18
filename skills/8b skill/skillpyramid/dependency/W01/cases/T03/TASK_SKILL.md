# Product Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-nova using pre-existing treated core, activated joint, and formed core components through sequential processing, tuning, and submission.

## Possible Strategies
1. Execute missing processing steps in this order: calibrate_bench → shape_joint → assemble_unit → tune_unit
2. Verify prerequisites before each operation using inspect
3. Submit final product-nova via finish_work_order after all required outputs are available

## Retrieved Lessons
- **Core and joint processing sequence** (dependency-w01-r19): Requires calibrate_bench before assemble_unit
- **Mandatory tuning step** (dependency-w01-r07): tune_unit is required after assembly
- **Direct shaping from activated joint** (dependency-w01-r04): shape_joint can be executed directly when activate_joint is present

## Execution Checklist
1. **Verify prerequisites**: 
   - Confirm treat_core, activate_joint, and form_core are available via inspect
   - Ensure no missing prerequisites for calibrate_bench

2. **Calibrate fixture**: 
   - Execute `calibrate_bench` to produce calibrated fixture output
   - Check available_outputs after completion

3. **Shape joint**: 
   - Run `shape_joint` using pre-existing activate_joint
   - Verify shaped_joint output is available

4. **Assemble unit**: 
   - Execute `assemble_unit` with shaped_joint and form_core
   - Confirm assembly-station output is available

5. **Tune unit**: 
   - Run `tune_unit` on assembled unit
   - Ensure tuning-station output is available

6. **Submit product**: 
   - Use `finish_work_order` to submit completed product-nova
   - Confirm submission tool is correctly specified (finish_work_order)

## Cautions
- Do not skip calibrate_bench as it is a prerequisite for assemble_unit
- Avoid repeating any completed operation to prevent workpiece scrap
- Ensure all required outputs (from calibrate_bench, shape_joint, assemble_unit, tune_unit) are available before submission
- Monitor remaining work_units (24 available) and remaining_calls (32) to optimize resource usage