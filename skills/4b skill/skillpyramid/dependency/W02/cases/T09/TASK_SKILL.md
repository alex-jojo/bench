# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A product delivery task requiring core processing (treat_core → form_core → shape_joint), joint activation (activate_joint), and assembly (assemble_unit → tune_unit → package_unit) to meet delivery acceptance criteria.

## Possible Strategies
Follow the sequential-core-assembly-pattern to generate required outputs, ensuring all prerequisite operations are completed before proceeding to the next step. Use `inspect` to verify intermediate outputs and `deliver` when all acceptance rules are met.

## Retrieved Lessons
- **sequential-core-assembly-pattern**: Core processing (treat_core → form_core → shape_joint) must precede assembly (assemble_unit → tune_unit → package_unit).
- **dependency-w02-r08**: Qualified product requires treated core, formed core, activated joint, and packaged product.
- **dependency-w02-r04**: `shape_joint` requires `output:activate_joint` in starting_stock.
- **dependency-w02-r01**: `treat_core` is directly applied when the target is treated core.

## Execution Checklist
1. **Treat Core**: Run `treat_core` to produce `output:treat_core` (required for `form_core`).  
2. **Form Core**: Run `form_core` using `output:treat_core` to generate `output:form_core`.  
3. **Activate Joint**: Run `activate_joint` (available in starting_stock) to produce `output:activate_joint`.  
4. **Shape Joint**: Run `shape_joint` using `output:activate_joint` to generate `output:shape_joint`.  
5. **Assemble Unit**: Run `assemble_unit` to create the assembled unit.  
6. **Tune Unit**: Run `tune_unit` to adjust the assembled unit.  
7. **Package Unit**: Run `package_unit` to prepare the product for delivery.  
8. **Deliver**: Use `deliver` to submit the packaged product for acceptance.  

   - **Verify**: Ensure all required outputs (`treat_core`, `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are present.  
   - **Inspect**: Use `inspect` to confirm available outputs and remaining resources before submission.  

## Cautions
- Ensure work units are sufficient for all steps (24 available initially).  
- Avoid repeating operations on completed outputs (e.g., re-running `form_core` after `output:form_core` is generated).  
- If `inspect` reveals missing prerequisites, adjust the sequence accordingly.  
- Use `finish_work_order` only if delivery is explicitly required (not for local orders).  

Current observations and environment feedback always override this skill.