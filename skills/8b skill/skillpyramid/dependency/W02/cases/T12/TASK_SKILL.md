# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by executing required processing steps on pre-existing core and joint components from starting stock, then submit for acceptance.

## Possible Strategies
1. Verify starting stock components (formed core, calibrated fixture, activated joint, treated core) are available
2. Execute missing processing steps in optimal order: shape_joint → assemble_unit
3. Ensure all required outputs for product-luma are achieved
4. Submit completed product using finish_work_order

## Retrieved Lessons
- **dependency-w02-r05**: Sequential processing order (form_core → activate_joint → shape_joint → calibrate_bench → assemble_unit → finish_work_order) successfully produces product-luma
- **dependency-w02-r18**: Product-luma requires form_core, shape_joint, calibrate_bench, treat_core, and activate_joint outputs
- **dependency-w02-r19**: Product acceptance requires all listed processing outputs (treat_core, form_core, shape_joint, calibrate_bench, assemble_unit)

## Execution Checklist
1. **Inspect** available_outputs to confirm starting stock components are present:
   - Check for output:form_core (already present)
   - Check for output:calibrate_bench (already present)
   - Check for output:activate_joint (already present)
   - Check for output:treat_core (already present)

2. **Run shape_joint** if output:shape_joint is missing:
   - Requires no inputs (already present in starting stock)
   - Produces output:shape_joint

3. **Run assemble_unit** if output:assemble_unit is missing:
   - Requires inputs: form_core, activate_joint, shape_joint, calibrate_bench
   - Produces output:assemble_unit

4. **Submit** using finish_work_order when all required outputs (form_core, shape_joint, calibrate_bench, treat_core, activate_joint, assemble_unit) are available

## Cautions
- Starting stock includes some completed outputs but not all
- Resource limits (24 work units, 32 calls) must be respected
- Processing order affects success probability
- Submission requires complete product-luma outputs
- Verify all required outputs are present before submission
Current observations and environment feedback always override this skill.