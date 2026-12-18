# Product Orion Sequential Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the product-orion production by executing missing processing steps and submitting the final product using the finish_work_order tool.

## Possible Strategies
1. Confirm all required outputs are present in starting_stock or previous processing
2. Execute missing processing steps in optimal order
3. Submit completed product-orion for acceptance

## Retrieved Lessons
- **direct-tool-application**: Apply tools directly when inputs are available
- **dependency-w12-r07**: Sequential processing requires tune_unit after core/treatment/assembly
- **dependency-w12-r08**: Delivery requires full output chain before final submission

## Execution Checklist
1. **Verify Starting Stock**: 
   - Confirm formed_core, shaped_joint, calibrated_fixture, activated_joint, treated_core, and assembly-station outputs are present
2. **Check Missing Processing**:
   - Determine if tune_unit output is missing (required for product-orion acceptance)
3. **Execute Required Steps**:
   - If tune_unit is missing: Run `tune_unit` to produce tuning-station output
4. **Submit Final Product**:
   - Use `finish_work_order` to submit all required outputs for product-orion acceptance

## Cautions
- Ensure all prerequisites are met before each processing step
- Verify work_unit availability (minimum 24 units required)
- Do not execute unnecessary steps like calibrate_bench or package_unit
- Submission requires all outputs from tune_unit, form_core, treat_core, and assemble_unit

Current observations and environment feedback always override this skill.