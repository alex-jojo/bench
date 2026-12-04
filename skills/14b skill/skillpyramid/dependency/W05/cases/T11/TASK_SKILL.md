# Product Delivery Sequence with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly-and-delivery workflow requiring sequential processing of core outputs followed by delivery submission

## Possible Strategies
Validate prerequisites using existing outputs, perform sequential assembly/tuning/packaging, then deliver using validated submission tool. Key steps: assemble_unit → tune_unit → package_unit → deliver.

## Retrieved Lessons
- Prerequisite validation for product assembly workflows (dependency-w05-r19): Confirm all required inputs are available before executing core operations
- Delivery sequence validation with core processing checks (dependency-w05-r08): Sequential execution of assemble_unit, tune_unit, package_unit followed by delivery
- Core operation prerequisite verification patterns (core-formation-prerequisite-validation): Mandatory inspection before each processing step to confirm input availability

## Execution Checklist
1. **Inspect** to confirm availability of `output:treat_core` and `output:form_core` in starting_stock
2. **Execute** `assemble_unit` to produce `output:assemble_unit`
3. **Inspect** to confirm `output:assemble_unit` is available
4. **Execute** `tune_unit` to produce `output:tune_unit`
5. **Inspect** to confirm `output:tune_unit` is available
6. **Execute** `package_unit` to produce `output:package_unit`
7. **Inspect** to confirm `output:package_unit` is available
8. **Submit** using `deliver` tool when all required outputs are validated

## Cautions
- Ensure no redundant processing of already-present outputs (treat_core/form_core)
- Verify work_units sufficient for remaining steps (24 units available, 3 steps requiring 1 unit each)
- Maintain correct operation order to prevent scrapping (repeating steps scrapps workpiece)
- Use inspect before each processing step to confirm available_outputs meets prerequisites
- Confirm deliver tool is the correct submission method for this work order

Current observations and environment feedback always override this skill.