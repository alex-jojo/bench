# Product Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-nova using pre-existing activated joint and treated core from starting stock, following minimal required processing steps.

## Possible Strategies
1. Use existing activated joint to shape joint (no calibration needed)
2. Form core directly from treated core (skip treatment step)
3. Assemble unit with shaped joint and formed core
4. Tune unit for final quality check
5. Submit via finish_work_order when all requirements are met

## Retrieved Lessons
- **dependency-w07-r04**: Direct shaping of joint when activated joint is available
- **dependency-w07-r02**: Form core directly from treated stock
- **dependency-w07-r07**: Product-nova requires assembly and tuning without packaging
- **dependency-w07-r19**: Core treatment and assembly are critical but calibration is optional

## Execution Checklist
1. **Confirm prerequisites**: 
   - Check activated_joint is available (already present)
   - Verify treat_core is available (already present)
   - Ensure work_units ≥ 24 (24 available)

2. **Shape Joint**: 
   - Execute `shape_joint` to produce `output:shape_joint`
   - Confirm shaped_joint in available_outputs

3. **Form Core**: 
   - Execute `form_core` to produce `output:form_core`
   - Verify formed_core in available_outputs

4. **Assemble Unit**: 
   - Execute `assemble_unit` using shaped_joint and formed_core
   - Confirm assemble_unit output is available

5. **Tune Unit**: 
   - Execute `tune_unit` to finalize product readiness
   - Validate tuning-station output

6. **Final Submission**: 
   - Use `finish_work_order` to submit product-nova
   - Ensure all required outputs (assemble_unit, tune_unit) are present

## Cautions
- Do not perform redundant steps (e.g., treat_core or calibrate_bench)
- Verify each output is available before proceeding
- Avoid exceeding work_units (24 available for this workflow)
- Submission requires complete assembly and tuning outputs only
Current observations and environment feedback always override this skill.