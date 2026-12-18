# Product Delivery Sequence with Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential workflow to produce a qualified product by completing all required processing steps and validating outputs before delivery submission.

## Possible Strategies
1. Execute core formation (`form_core`) first to create the foundational component
2. Shape the joint (`shape_joint`) and activate it (`activate_joint`) for assembly readiness
3. Calibrate the bench (`calibrate_bench`) to ensure precision in subsequent steps
4. Assemble the unit (`assemble_unit`) using the prepared components
5. Tune the assembled unit (`tune_unit`) for functional optimization
6. Package the final product (`package_unit`) for delivery
7. Validate all required outputs through inspection
8. Submit the product for delivery using the `deliver` tool

## Retrieved Lessons
- **execute-tool-directly**: Execute tools directly when prerequisites are met in starting_stock
- **dependency-w10-r19**: Validate required outputs before submission to ensure deliverable acceptance
- **direct-core-formation**: Use `form_core` when core treatment is required, even if not explicitly stated in starting_stock

## Execution Checklist
1. **form_core** - Run core-forming station to produce formed core output
   - Verify `output:form_core` appears in available_outputs
2. **shape_joint** - Run joint-shaping station to produce shaped joint output
   - Confirm `output:shape_joint` is available
3. **activate_joint** - Run joint-activation station to produce activated joint output
   - Check `output:activate_joint` is present
4. **calibrate_bench** - Run fixture calibration to produce calibrated fixture output
   - Ensure `output:calibrate_bench` is in available_outputs
5. **assemble_unit** - Run assembly station to produce assembly-station output
   - Validate `output:assemble_unit` is available
6. **tune_unit** - Run tuning station to produce tuning-station output
   - Confirm `output:tune_unit` is present
7. **package_unit** - Run packaging station to produce packaging-station output
   - Check `output:package_unit` is available
8. **inspect** - Read available_outputs and remaining resources
   - Verify all required outputs are present and work_units are sufficient
9. **deliver** - Submit the product for delivery acceptance
   - Ensure all acceptance rule outputs are available before submission

## Cautions
- Work units are limited (24 available); optimize processing order to avoid depletion
- Incorrect processing order causes permanent failure - follow the sequence strictly
- Submission requires complete output set - missing any step invalidates the product
- Remaining calls limit (32 available) - prioritize critical steps first
- If any step fails, restart from the first failed operation to avoid permanent scrap
- Always inspect available_outputs after each processing step to confirm success
- Do not skip steps even if outputs appear in starting_stock - follow the required sequence
- Monitor remaining_calls to ensure submission can be completed within the call limit

Current observations and environment feedback always override this skill.