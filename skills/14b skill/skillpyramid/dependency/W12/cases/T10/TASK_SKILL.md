# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product delivery when the treated core is pre-present in starting stock

## Possible Strategies
Execute required processing steps in optimal sequence to generate all delivery prerequisites, then submit via deliver tool while minimizing resource expenditure

## Retrieved Lessons
- **dependency-w12-r19** confirms that all required outputs (form_core, treat_core, activate_joint, shape_joint, calibrate_bench, assemble_unit, tune_unit, package_unit) must be explicitly generated for product-orion acceptance
- **dependency-w12-r10** validates that deliver requires all listed outputs and confirms the observed processing sequence
- **dependency-w12-r05** establishes a resource-efficient processing order for core assembly

## Execution Checklist
1. Inspect to confirm treat_core is present in starting_stock
2. Execute form_core to generate output:form_core
3. Execute assemble_unit to generate output:assemble_unit
4. Execute activate_joint to generate output:activate_joint
5. Execute shape_joint to generate output:shape_joint
6. Execute calibrate_bench to generate output:calibrate_bench
7. Execute tune_unit to generate output:tune_unit
8. Execute package_unit to generate output:package_unit
9. Verify all required outputs are present via inspection
10. Submit product via deliver tool

## Cautions
- Avoid redundant processing steps that would scrap the workpiece
- Ensure correct processing order as per acceptance rules
- Monitor work_units to prevent exhaustion during critical steps
- Do not submit before all required outputs are explicitly generated

Current observations and environment feedback always override this skill.