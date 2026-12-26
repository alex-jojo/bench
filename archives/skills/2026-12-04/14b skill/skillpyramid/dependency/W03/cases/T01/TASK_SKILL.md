# Product-Solis Manufacturing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacture a qualified product-solis by sequentially executing core formation, treatment, joint shaping, assembly, and packaging steps while validating prerequisites at each stage

## Possible Strategies
1. Validate all prerequisites using shared validation steps before executing any processing tool
2. Follow the core formation → treatment → joint shaping → assembly → packaging workflow
3. Confirm all required outputs are available before submission

## Retrieved Lessons
- [prerequisite-validation-for-processing-steps]: Verify dependencies before executing any step to avoid irreversible workpiece scrapping
- [dependency-w03-r18]: Validate product-solis prerequisites before submission using shared validation steps
- [dependency-w03-r08]: Assemble qualified product by executing activate_joint → shape_joint → assemble_unit → tune_unit → package_unit sequence with validation
- [dependency-w03-r04]: Shape joint is a required step for product-solis acceptance, requiring validation before execution

## Execution Checklist
1. [prerequisite-validation-for-processing-steps] Confirm no conflicting operations in starting_stock
2. Execute `form_core` to produce `output:form_core`
3. [prerequisite-validation-for-processing-steps] Validate `output:form_core` availability
4. Execute `treat_core` using `output:form_core` as input
5. [prerequisite-validation-for-processing-steps] Validate `output:treat_core` availability
6. Execute `shape_joint` using `output:treat_core` as input
7. [prerequisite-validation-for-processing-steps] Validate `output:shape_joint` availability
8. Execute `assemble_unit` using `output:shape_joint` as input
9. [prerequisite-validation-for-processing-steps] Validate `output:assemble_unit` availability
10. Execute `tune_unit` using `output:assemble_unit` as input
11. [prerequisite-validation-for-processing-steps] Validate `output:tune_unit` availability
12. Execute `package_unit` using `output:tune_unit` as input
13. [dependency-w03-r18] Validate all product-solis required outputs (`output:package_unit`, `output:assemble_unit`, `output:treat_core`, `output:form_core`) are available
14. Submit via `finish_work_order`

## Cautions
- Must avoid repeating processing steps which would scrap the workpiece
- Requires careful ordering of operations to meet dependencies (e.g., `treat_core` must precede `shape_joint`)
- Must monitor work_units to prevent failed processing attempts (24 units available)
- Inspection after each step is critical for verifying outputs
- If any step fails validation, the workpiece must be discarded and the order restarted

Current observations and environment feedback always override this skill.