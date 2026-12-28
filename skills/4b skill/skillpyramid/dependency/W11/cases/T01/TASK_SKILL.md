# Product Orion Assembly Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized process pattern for producing a qualified product-orion product through sequential core treatment, joint shaping, and assembly.

## Possible Strategies
1. Start with core treatment (`treat_core`) to generate the required `output:treat_core`
2. Use pre-existing `output:activate_joint` for joint shaping (`shape_joint`)
3. Follow with calibration (`calibrate_bench`) and tuning (`tune_unit`)
4. Assemble components using `assemble_unit` and package with `package_unit`
5. Submit via `finish_work_order` when all required outputs are confirmed

## Retrieved Lessons
- **sequential-product-delivery-pipeline**: Emphasizes dependency chains and submission via legal tools
- **dependency-w11-r01**: Confirms `treat_core` is the sole path to `output:treat_core`
- **dependency-w11-r07**: Validates processing sequence (shape_joint → calibrate_bench → tune_unit)
- **dependency-w11-r04**: Demonstrates direct application of `shape_joint` to pre-existing `activate_joint`

## Execution Checklist
1. Verify `output:treat_core` is available (execute `treat_core` if not present)
2. Confirm `output:activate_joint` is in starting stock
3. Run `treat_core` to produce `output:treat_core`
4. Run `shape_joint` using `output:activate_joint`
5. Run `calibrate_bench` to produce `output:calibrate_bench`
6. Run `tune_unit` to produce `output:tune_unit`
7. Assemble components using `assemble_unit` (requires `treat_core` and `shape_joint`)
8. Package assembled unit with `package_unit`
9. Check `available_outputs` for `treat_core`, `shape_joint`, `calibrate_bench`, `tune_unit`, `assemble_unit`, `package_unit`
10. Execute `finish_work_order` when all required outputs are confirmed

## Cautions
- Missing any prerequisite output (e.g., `treat_core` or `activate_joint`) will permanently scrap the workpiece
- Must maintain exact processing order to avoid invalid states
- Repeating completed operations (e.g., `treat_core` after completion) is invalid and scraps the workpiece
- Use `finish_work_order` only when all required outputs are confirmed in `available_outputs`
- Work units and calls are limited - prioritize operations that produce required outputs first
- Pre-existing `output:activate_joint` can be reused but not reprocessed