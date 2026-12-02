# Product-Orion Production Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-orion by executing missing processing steps and submitting the completed product.

## Possible Strategies
1. Verify pre-existing components: formed core, shaped joint, calibrated fixture, activated joint, treated core, and assembly-station output from starting stock.
2. Execute missing steps: tune_unit and package_unit.
3. Submit the final product using finish_work_order.

## Retrieved Lessons
- **Core and Joint Prerequisites**: Leverage pre-existing formed core, shaped joint, calibrated fixture, activated joint, and treated core from starting stock (dependency-w12-r07, dependency-w12-r19).
- **Tuning Requirement**: Execute tune_unit before final assembly to ensure functional alignment (dependency-w12-r07).
- **Packaging Step**: Package the unit before submission to meet product-orion acceptance criteria (dependency-w12-r19).

## Execution Checklist
1. **Check Tune Unit**:  
   - If `tune_unit` output is not available, execute `tune_unit` to produce `output:tune_unit`.  
   - Verify via `inspect` that `tune_unit` is completed.  

2. **Check Packaging**:  
   - If `package_unit` output is not available, execute `package_unit` to produce `output:package_unit`.  
   - Verify via `inspect` that `package_unit` is completed.  

3. **Submit Product**:  
   - Use `finish_work_order` to submit the completed product-orion.  
   - Confirm all required outputs (`assemble_unit`, `tune_unit`, `package_unit`, and core/joint components) are available via `inspect`.  

## Cautions
- Ensure `tune_unit` is executed before packaging to avoid functional misalignment.  
- Do not omit `package_unit` as it is a required step for product-orion acceptance.  
- Submission depends on all outputs being validated via `inspect`.  
- Starting stock includes pre-formed components, but missing steps like `tune_unit` must be completed.  
Current observations and environment feedback always override this skill.