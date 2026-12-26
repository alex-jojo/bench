# Product-Luma Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A sequential product assembly task requiring core processing, joint shaping, unit assembly, tuning, and packaging to meet product-luma specifications.

## Possible Strategies
Follow the product-creation-pattern to process the treated core into a qualified product-luma via core shaping, joint activation, assembly, and packaging. Leverage dependency-w03-r08 for qualified product target validation and dependency-w03-r05 for luma product specification alignment.

## Retrieved Lessons
- **product-creation-pattern**: Core preparation (form_core), joint processing (activate_joint/shape_joint), unit assembly (assemble_unit), and packaging (package_unit) as sequential operations.
- **dependency-w03-r08**: Qualified product target achieved through pre-existing treated_core and formed_core, with tuning and packaging as final steps.
- **dependency-w03-r05**: Luma product requires treat_core → form_core → activate_joint → shape_joint → assemble_unit sequence.

## Execution Checklist
1. **Verify Prerequisites**: Confirm `output:treat_core` is available (already present in starting stock).  
2. **Run Form Core**: Execute `form_core` to generate `output:form_core` (required for joint processing).  
3. **Activate Joint**: Use `activate_joint` to prepare the joint for shaping.  
4. **Shape Joint**: Run `shape_joint` to finalize joint structure.  
5. **Assemble Unit**: Execute `assemble_unit` to combine core and joint components.  
6. **Tune Unit**: Apply `tune_unit` to optimize the assembled product.  
7. **Package Unit**: Run `package_unit` to prepare the final product for delivery.  
8. **Submit Product**: Use `finish_work_order` to submit the completed product-luma when all outputs are validated.  

**State Checks**:  
- Ensure `output:form_core` is generated before joint processing.  
- Confirm all required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are present before submission.  
- Validate no redundant steps are performed (e.g., re-running completed operations).  

## Cautions
- Missing prerequisites (e.g., untreated core, unshaped joint) permanently scrap the workpiece.  
- Limited work units (24) require efficient use of resources.  
- Submit only when all acceptance criteria are met (all required outputs present).  
- If `form_core` is not available, the workflow cannot proceed.  
- Avoid repeating completed operations to prevent workpiece scrapping.  

Current observations and environment feedback always override this skill.