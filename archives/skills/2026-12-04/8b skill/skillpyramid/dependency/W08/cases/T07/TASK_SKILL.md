# Product Delivery Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core treatment, joint shaping, unit assembly, tuning, packaging, and final delivery using pre-existing core components.

## Possible Strategies
1. Leverage existing treated_core and formed_core from starting stock
2. Generate shape_joint using available activate_joint
3. Assemble unit with form_core and shape_joint
4. Tune assembled unit
5. Package final product
6. Deliver completed product

## Retrieved Lessons
- **treat-core-production**: Directly use existing treated_core from starting stock
- **dependency-w08-r04**: Shape joint requires activate_joint (already present) and treat_core (already present)
- **dependency-w08-r09**: Sequential workflow for delivery includes assemble_unit, tune_unit, and package_unit
- **dependency-w08-r19**: Delivery requires package_unit and treat_core production

## Execution Checklist
1. **Confirm prerequisites**: 
   - Check available_outputs contains `treat_core` and `form_core` (already present)
   - Confirm `activate_joint` is available (already present)

2. **Shape Joint**:
   - Execute `shape_joint` tool
   - Verify `output:shape_joint` appears in available_outputs

3. **Assemble Unit**:
   - Execute `assemble_unit` tool
   - Confirm `output:assemble_unit` is in available_outputs

4. **Tune Unit**:
   - Execute `tune_unit` tool
   - Validate `output:tune_unit` appears in available_outputs

5. **Package Unit**:
   - Execute `package_unit` tool
   - Ensure `output:package_unit` is in available_outputs

6. **Deliver Product**:
   - Execute `deliver` tool
   - Confirm delivery acceptance and order completion

## Cautions
- Do not repeat any processing step after output is confirmed
- Verify work_units (24 available) are sufficient for all operations
- Ensure all required outputs are present before submission
- Monitor remaining_calls (32 available) to avoid exceeding limits
- If any step fails, inspect available_outputs and retry missing prerequisites