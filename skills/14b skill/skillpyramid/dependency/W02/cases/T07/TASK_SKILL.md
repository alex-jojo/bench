# Product Delivery Sequential Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product assembly and delivery requiring sequential processing of assembly, tuning, and packaging steps, with pre-existing core and joint outputs.  

## Possible Strategies  
1. Verify pre-existing components (`treated_core`, `formed_core`, `shaped_joint`, `activated_joint`) via `inspect`.  
2. Execute missing assembly steps in sequence: `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`.  
3. Confirm all delivery prerequisites are met before submission.  

## Retrieved Lessons  
- **dependency-w02-r08**: Confirmed that `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` are required in sequence for delivery.  
- **product-assembly-sequential-workflow**: Emphasized strict sequential dependencies and verification via `inspect`.  
- **sequential-product-assembly-prerequisite-workflow**: Highlighted that submission requires all outputs in the acceptance rule (including `package_unit`).  

## Execution Checklist  
1. **Inspect** to confirm `treated_core`, `formed_core`, `shaped_joint`, and `activated_joint` are present in `available_outputs`.  
2. **Run `calibrate_bench`** to produce `output:calibrate_bench` (prerequisite for assembly).  
3. **Run `assemble_unit`** to produce `output:assemble_unit` (requires `calibrate_bench`).  
4. **Run `tune_unit`** to produce `output:tune_unit` (requires `assemble_unit`).  
5. **Run `package_unit`** to produce `output:package_unit` (requires `tune_unit`).  
6. **Inspect** again to verify all delivery prerequisites are met: `package_unit`, `assemble_unit`, `tune_unit`, `treated_core`, and `formed_core`.  
7. **Call `deliver`** to submit the product for delivery acceptance.  

## Cautions  
- Avoid repeating completed operations (e.g., `shape_joint` or `treat_core`) to prevent scrapping the workpiece.  
- Ensure `work_units` are sufficient for each step (minimum 5 units required for assembly, tuning, and packaging).  
- If `inspect` reveals missing prerequisites at any step, halt and diagnose before proceeding.  

Current observations and environment feedback always override this skill.