# Product-Luma Manufacturing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-assembly task to produce a qualified product-luma product with minimal calls and work unit expenditure

## Possible Strategies
1. Validate prerequisites through inspection before executing any processing step
2. Sequence core-dependent operations in the order: form_core → activate_joint → shape_joint → assemble_unit
3. Execute tuning and packaging steps as needed
4. Validate final product against acceptance rules before submission

## Retrieved Lessons
- **prerequisite-validation-for-processing-steps**: Validate dependencies before processing to avoid irreversible workpiece scrapping
- **dependency-w03-r10**: Joint activation/shaping sequence (activate_joint → shape_joint) precedes assembly for product-luma
- **dependency-w03-r02**: Form core output production requires validation when not present in starting stock
- **dependency-w03-r05**: Core preparation sequence (treat_core → form_core) precedes joint operations

## Execution Checklist
1. [Inspect] Confirm available_outputs and starting_stock contents
2. [Validate prerequisites] For form_core production if output:form_core is not present in starting_stock
3. [Execute form_core] If required to generate output:form_core
4. [Validate prerequisites] For activate_joint (requires output:form_core and output:treat_core)
5. [Execute activate_joint] To produce output:activate_joint
6. [Validate prerequisites] For shape_joint (requires output:activate_joint)
7. [Execute shape_joint] To produce output:shape_joint
8. [Validate prerequisites] For assemble_unit (requires output:shape_joint and output:form_core)
9. [Execute assemble_unit] To produce product-luma
10. [Submit] Use finish_work_order to confirm target completion

## Cautions
- Single-use processing operations must not be repeated (repeats permanently scrap the workpiece)
- Resource constraints (work_units=24, remaining_calls=32) require efficient sequencing
- Inspection must confirm outputs before proceeding to subsequent steps
- Validate prerequisites explicitly for each processing step to avoid errors
- If form_core is not present in starting_stock, it must be generated before proceeding to joint operations

Current observations and environment feedback always override this skill.