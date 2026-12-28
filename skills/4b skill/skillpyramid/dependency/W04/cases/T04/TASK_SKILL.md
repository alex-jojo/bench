# Product-Luma Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma by processing the treated core through core preparation, joint shaping, unit assembly, tuning, and packaging.

## Possible Strategies
Follow the product-processing-workflow to sequence core preparation (form_core), joint shaping (shape_joint), unit assembly (assemble_unit), tuning (tune_unit), and packaging (package_unit). Use the starting stock's treated core as the core component.

## Retrieved Lessons
- **product-processing-workflow**: Core preparation (treat_core → form_core) and sequential tool usage are required.
- **dependency-w04-r09**: Required outputs (activate_joint, shape_joint, assemble_unit, tune_unit, package_unit) must be completed for delivery.
- **dependency-w04-r10**: Pre-supplied outputs (treated_core, formed_core) may reduce processing steps, but all required outputs must be present for submission.

## Execution Checklist
1. **Form Core**: Run `form_core` to generate the formed core from the pre-supplied treated core.  
2. **Activate Joint**: Run `activate_joint` to prepare the joint.  
3. **Shape Joint**: Run `shape_joint` to finalize the joint.  
4. **Assemble Unit**: Run `assemble_unit` to combine the core and joint.  
5. **Tune Unit**: Run `tune_unit` to optimize the assembled unit.  
6. **Package Unit**: Run `package_unit` to finalize the product.  
7. **Submit**: Use `finish_work_order` to submit the packaged product for acceptance.

## Cautions
- **Irreversible Processing**: All steps are single-use. Ensure all prerequisites (e.g., treated_core, form_core) are available before proceeding.  
- **Resource Constraints**: Limited work units (24) and calls (32) require optimizing step order to avoid excess costs.  
- **Pre-Supplied Outputs**: The treated core is already present, but other steps (e.g., form_core, activate_joint) must be completed as required by the acceptance criteria.  

Current observations and environment feedback always override this skill.