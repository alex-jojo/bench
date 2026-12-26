# Product-Luma Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly for qualified product-luma, ensuring all required outputs are present for acceptance.

## Possible Strategies
1. Verify starting_stock contains required pre-processed components (formed core, treated core, calibrated fixture, activated joint).
2. Execute missing processing steps in sequence: shape_joint → assemble_unit → tune_unit → package_unit.
3. Submit via finish_work_order once all product-luma acceptance criteria are met.

## Retrieved Lessons
- **dependency-w03-r09** confirms that product-luma requires `shape_joint`, `assemble_unit`, and other core/joint steps even when some outputs are pre-present.
- **dependency-w03-r19** highlights that missing assembly or packaging steps may cause submission rejection despite core/joint completion.
- **dependency-w03-r04** validates that `shape_joint` is required when `output:activate_joint` is present but `output:shape_joint` is not.

## Execution Checklist
1. **Inspect** to confirm available_outputs includes:  
   - `output:form_core` (formed core)  
   - `output:treat_core` (treated core)  
   - `output:calibrate_bench` (calibrated fixture)  
   - `output:activate_joint` (activated joint)  
   - **Excludes**: `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`

2. **Run `shape_joint`** to generate `output:shape_joint` (required for product-luma acceptance).

3. **Run `assemble_unit`** using:  
   - `output:form_core` (formed core)  
   - `output:calibrate_bench` (calibrated fixture)  
   - `output:shape_joint` (shaped joint)  
   → Produces `output:assemble_unit`.

4. **Run `tune_unit`** using `output:assemble_unit` → Produces `output:tune_unit`.

5. **Run `package_unit`** using `output:tune_unit` → Produces `output:package_unit`.

6. **Submit via `finish_work_order`** when all required outputs are present:  
   - `output:form_core`  
   - `output:treat_core`  
   - `output:calibrate_bench`  
   - `output:activate_joint`  
   - `output:shape_joint`  
   - `output:assemble_unit`  
   - `output:tune_unit`  
   - `output:package_unit`

## Cautions
- Do not reprocess already-present outputs (e.g., `output:form_core` or `output:calibrate_bench`).
- Ensure work_units ≥ 4 (for 4 processing steps: shape_joint, assemble_unit, tune_unit, package_unit).
- Avoid repeating operations after inspection confirms success (scraps the workpiece).
- If `finish_work_order` fails, verify all product-luma acceptance rule outputs are present.

Current observations and environment feedback always override this skill.