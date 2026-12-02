# Product-Luma Assembly Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential product assembly for product-luma targets requiring core, joint, and calibration outputs

## Possible Strategies
Follow strict sequential dependencies: 
1. Confirm starting_stock via inspection
2. Complete missing prerequisites (shape_joint, calibrate_bench, assemble_unit)
3. Verify all acceptance criteria through inspection
4. Submit via finish_work_order

## Retrieved Lessons
- **product-assembly-sequential-workflow**: Enforces strict sequential dependencies between processing steps
- **dependency-w02-r05**: Highlights pre-existing core/joint outputs in starting_stock
- **sequential-product-assembly-prerequisite-workflow**: Emphasizes prerequisite validation before processing

## Execution Checklist
1. **Inspect** to confirm available_outputs contains:
   - `output:form_core` (already present)
   - `output:treat_core` (already present)
   - `output:activate_joint` (already present)
   - Verify no prior completion of `shape_joint`, `calibrate_bench`, or `assemble_unit`

2. **Execute missing prerequisites** in this order:
   - Run `shape_joint` (requires `output:activate_joint` as input)
   - Run `calibrate_bench` (no prerequisites)
   - Run `assemble_unit` (requires `output:shape_joint` and `output:calibrate_bench`)

3. **Inspect** again to confirm:
   - All required outputs are present in available_outputs
   - No redundant operations were executed

4. **Finish work order** using `finish_work_order` tool when:
   - All product-luma acceptance criteria are satisfied
   - `assemble_unit` output is available
   - Resource constraints (work_units, calls) are within limits

## Cautions
- Avoid re-running completed operations (e.g., `form_core`, `treat_core`, `activate_joint`) as this would scrap the workpiece
- Ensure `shape_joint` is completed before `calibrate_bench` and `assemble_unit`
- Verify `assemble_unit` is the final required output for product-luma (no need for `tune_unit` or `package_unit` unless explicitly required)
- Always inspect after critical steps to confirm outputs are available before proceeding

Current observations and environment feedback always override this skill.