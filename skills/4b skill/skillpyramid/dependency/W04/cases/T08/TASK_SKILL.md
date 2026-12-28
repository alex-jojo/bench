# Product-Solis Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-solis by executing required processing steps in sequence, leveraging pre-supplied outputs and available tools.

## Possible Strategies
1. Start with the pre-supplied treated core.  
2. Process the core to form it (form_core).  
3. Activate and shape the joint (activate_joint → shape_joint).  
4. Assemble the unit (assemble_unit).  
5. Calibrate the bench (calibrate_bench).  
6. Tune the unit (tune_unit).  
7. Package the unit (package_unit).  
8. Submit the final product via finish_work_order.  

## Retrieved Lessons
- **product-processing-workflow**: Sequential tool usage with dependency chains.  
- **dependency-w04-r09**: Required outputs include `package_unit` and intermediate steps.  
- **dependency-w04-r10**: Pre-supplied outputs (e.g., `tune_unit`) may reduce required steps.  

## Execution Checklist
1. **Verify starting stock**:  
   - Treated core (`treat_core`) is pre-supplied.  
   - All other processing steps (form_core, activate_joint, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) are unperformed.  

2. **Execute form_core**:  
   - Run `form_core` to generate `form_core` output.  
   - Confirm `form_core` is produced (no failure).  

3. **Activate joint**:  
   - Run `activate_joint` to generate `activate_joint` output.  
   - Confirm `activate_joint` is produced.  

4. **Shape joint**:  
   - Run `shape_joint` to generate `shape_joint` output.  
   - Confirm `shape_joint` is produced.  

5. **Assemble unit**:  
   - Run `assemble_unit` to generate `assemble_unit` output.  
   - Confirm `assemble_unit` is produced.  

6. **Calibrate bench**:  
   - Run `calibrate_bench` to generate `calibrate_bench` output.  
   - Confirm `calibrate_bench` is produced.  

7. **Tune unit**:  
   - Run `tune_unit` to generate `tune_unit` output.  
   - Confirm `tune_unit` is produced.  

8. **Package unit**:  
   - Run `package_unit` to generate `package_unit` output.  
   - Confirm `package_unit` is produced.  

9. **Submit product**:  
   - Run `finish_work_order` to submit the product for acceptance.  
   - Confirm all required outputs (`form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.  

## Cautions
- **No redundant processing**: Skip steps if their outputs are pre-supplied (e.g., `tune_unit` is already present).  
- **Order dependency**: All steps must be completed in sequence; skipping or reordering causes workflow failure.  
- **Resource limits**: Work units and calls are limited; avoid unnecessary steps.  
- **Final verification**: Use `inspect` to confirm all required outputs are available before submission.  

Current observations and environment feedback always override this skill.