# Product Delivery Sequence with Direct Tool Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute required processing steps in optimal order using direct tool calls, validate outputs through inspection, and submit when all acceptance criteria are met.

## Possible Strategies
1. Use the activated joint from starting stock to directly shape the joint
2. Treat the core to produce treated_core output
3. Form the core using treated_core output
4. Assemble the unit using shaped joint and formed core
5. Calibrate the bench before tuning the unit
6. Package the final product
7. Verify all outputs through inspection before delivery

## Retrieved Lessons
- **dependency-w10-r04**: Directly shape joint from activated joint in starting stock
- **direct-core-formation**: Use treat_core tool to create treated_core prerequisite for form_core
- **dependency-w10-r19**: Validate all required outputs before submission

## Execution Checklist
1. **treat_core** (requires 1 work unit) - Create treated_core from starting stock
2. **form_core** (requires 1 work unit) - Use treated_core output from previous step
3. **shape_joint** (no work units needed) - Use existing activated joint from starting stock
4. **assemble_unit** (requires 1 work unit) - Combine shaped joint and formed core
5. **calibrate_bench** (requires 1 work unit) - Prepare fixture for tuning
6. **tune_unit** (requires 1 work unit) - Finalize product adjustments
7. **package_unit** (requires 1 work unit) - Prepare product for delivery
8. **inspect** (no work units needed) - Verify all outputs are available
9. **deliver** (no work units needed) - Submit final product for delivery

## Cautions
- Monitor work units (24 available) and remaining calls (32)
- Ensure all prerequisite outputs are available before executing each tool
- Validate outputs through inspection after each processing step
- Do not skip calibration step before tuning
- Confirm all required outputs are present before using deliver tool

Current observations and environment feedback always override this skill.