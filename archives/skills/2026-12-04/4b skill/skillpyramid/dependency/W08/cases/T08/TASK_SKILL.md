# Produce Product-Nova Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A generalized task schema for executing ordered processing steps to produce a qualified product-nova, ensuring all intermediate outputs are generated before final submission.

## Possible Strategies
1. Start with the pre-supplied treated core output.
2. Execute sequential processing steps: shape_joint → assemble_unit → calibrate_bench → tune_unit.
3. Submit the final product via finish_work_order once all required outputs are validated.

## Retrieved Lessons
- **sequential-processing-pattern**: Enforces step-ordering to ensure cumulative outputs.
- **sequential-assembly-process-for-product-manufacturing**: Guides component integration through required steps.
- **dependency-w08-r07**: Validates that shape_joint, assemble_unit, calibrate_bench, and tune_unit are necessary for product-nova.

## Execution Checklist
1. **Shape the joint**: Run `shape_joint` to produce `output:shape_joint` using the pre-supplied `treat_core` as input.  
2. **Assemble the unit**: Run `assemble_unit` to produce `output:assemble_unit` using the shaped joint.  
3. **Calibrate the bench**: Run `calibrate_bench` to produce `output:calibrate_bench` using the assembled unit.  
4. **Tune the unit**: Run `tune_unit` to produce `output:tune_unit` using the calibrated bench.  
5. **Submit the product**: Use `finish_work_order` to end the work order once all required outputs are validated.  

## Cautions
- **No redundant processing**: Avoid reprocessing completed steps (e.g., re-running `shape_joint` after it’s already available).  
- **Verify prerequisites**: Ensure each step’s input is available before proceeding.  
- **Work unit constraints**: Each processing step consumes 1 work unit; monitor remaining resources.  
- **Order dependency**: Steps must follow the sequence `shape_joint → assemble_unit → calibrate_bench → tune_unit`.  

Current observations and environment feedback always override this skill.