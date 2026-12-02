# Product-Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential product assembly for product-nova requiring interdependent outputs in fixed order

## Possible Strategies
Leverage pre-stocked treated core, activated joint, and formed core outputs to complete remaining assembly steps with minimal calls, following interdependent processing order requirements

## Retrieved Lessons
- **sequential-product-assembly-schema**: Interdependent output requirements must be followed in fixed order (shape_joint → assemble_unit → calibrate_bench → tune_unit)
- **product-assembly-workflow**: Prerequisite operations must be completed before final submission (ensure all required outputs are present)
- **dependency-w01-r09**: Direct activation for target output requires specific processing sequence (verify outputs via inspection before submission)

## Execution Checklist
1. **Verify Starting Stock**: Confirm presence of `output:form_core`, `output:activate_joint`, and `output:treat_core` via inspection
2. **Execute Missing Assembly Steps**:
   - Run `shape_joint` to produce shaped joint output (required for assembly)
   - Run `assemble_unit` to produce assembly-station output
   - Run `calibrate_bench` to produce calibrated fixture output
   - Run `tune_unit` to produce tuning-station output
3. **Confirm Required Outputs**: Use inspection to verify availability of all required outputs for product-nova acceptance (including `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`)
4. **Submit via finish_work_order**: Only after all required outputs are confirmed present

## Cautions
- Avoid repeating completed operations (single-use processing)
- Ensure correct processing order (shape_joint must precede assemble_unit)
- Monitor work_units to prevent exhaustion (only 24 available, 6 already used)
- Do not skip inspection to verify output completeness before submission
- If any step fails, the workpiece is scrapped and the order ends

Current observations and environment feedback always override this skill.