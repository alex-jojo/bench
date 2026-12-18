# Product Nova Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-nova by completing required processing steps using available core and joint outputs, then submit the final product.

## Possible Strategies
Execute the following steps in sequence: calibrate_bench, shape_joint, assemble_unit, and tune_unit. Verify all required outputs are present before submission.

## Retrieved Lessons
- **dependency-w02-r09**: Sequential processing (activate_joint → calibrate_bench → form_core → shape_joint → assemble_unit → tune_unit) is optimal for product-nova.
- **dependency-w02-r19**: Product-nova requires all core processing outputs: treat_core, form_core, shape_joint, calibrate_bench, assemble_unit.
- **dependency-w02-r07**: Joint processing (shape_joint and activate_joint) must precede assembly.
- **dependency-w02-r10**: Full sequence includes calibrate_bench and tune_unit for product acceptance.

## Execution Checklist
1. **Confirm Starting Stock**: 
   - `treat_core` (already present)
   - `activate_joint` (already present)
   - `form_core` (already present)
2. **Run calibrate_bench** (requires no inputs, produces `output:calibrate_bench`)
3. **Run shape_joint** (requires no inputs, produces `output:shape_joint`)
4. **Run assemble_unit** (requires `output:calibrate_bench` and `output:shape_joint`, produces `output:assemble_unit`)
5. **Run tune_unit** (requires `output:assemble_unit`, produces `output:tune_unit`)
6. **Inspect** to verify all required outputs (`treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`) are available
7. **Submit** using `finish_work_order` when all outputs are confirmed

## Cautions
- Ensure no missing prerequisites for processing steps (e.g., `calibrate_bench` requires no inputs)
- Monitor work units (each step costs 1 unit; 4 steps will consume 4/24 units)
- Verify all required outputs are available before submission to avoid rejection
- Do not reorder steps after `assemble_unit` (e.g., skipping `tune_unit` will fail acceptance)
- Reusing unprocessed inputs (e.g., raw core without `form_core`) is invalid

Current observations and environment feedback always override this skill.