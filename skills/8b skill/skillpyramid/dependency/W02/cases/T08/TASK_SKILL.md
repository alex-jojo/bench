# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by sequentially executing required processing steps using pre-existing core and joint components.

## Possible Strategies
1. Execute missing core/joint processing steps using available tools
2. Assemble unit from core components
3. Tune assembled unit for quality
4. Package final product
5. Submit completed product for acceptance

## Retrieved Lessons
- **Core Preparation**: Use `shape_joint` (requires formed_core) and `calibrate_bench` (requires shaped joint) to complete missing core processing
- **Assembly Sequence**: `assemble_unit` requires form_core, shape_joint, calibrate_bench, and activate_joint (all available)
- **Final Validation**: `finish_work_order` requires all product-luma outputs to be complete

## Execution Checklist
1. **Confirm prerequisites**: 
   - `shape_joint` requires `output:formed_core` (already present)
   - `calibrate_bench` requires `output:shape_joint` (produced in step 1)
2. **Run shape_joint** (output:shape_joint)
3. **Run calibrate_bench** (output:calibrate_bench)
4. **Run assemble_unit** (requires form_core, shape_joint, calibrate_bench, activate_joint)
5. **Run tune_unit** (requires assemble_unit output)
6. **Run package_unit** (requires assemble_unit output)
7. **Submit via finish_work_order** (requires all product-luma outputs)

## Cautions
- Missing any core/joint processing step will invalidate submission
- Work units (24 available) must suffice for all operations
- Submission requires complete product-luma output (assemble_unit, tune_unit, package_unit)
- Repeating completed operations or missing prerequisites will scrap the workpiece
Current observations and environment feedback always override this skill.