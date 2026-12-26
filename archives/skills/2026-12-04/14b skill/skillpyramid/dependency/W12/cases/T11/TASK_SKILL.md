# Product Delivery Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-delivery workflow for qualified products requiring assembly, tuning, and packaging of pre-treated core components.  

## Possible Strategies  
1. Confirm availability of preloaded `treated_core` and `formed_core` outputs from starting_stock.  
2. Execute missing processing steps in the sequence: `activate_joint → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit`.  
3. Verify all required outputs are present before submission.  
4. Submit via `deliver` tool once all acceptance criteria are met.  

## Retrieved Lessons  
- **dependency-w12-r05**: Core-Assembly Sequence for Product-orion confirms that `form_core → assemble_unit → activate_joint → shape_joint → calibrate_bench → tune_unit` are critical steps for product qualification.  
- **dependency-w12-r19**: Product-orion Assembly Workflow highlights that missing `tune_unit` or `package_unit` will reject delivery, requiring explicit completion of all steps.  
- **dependency-w12-r10**: Product Delivery Sequence validates that `deliver` requires all outputs including `package_unit` and `tune_unit`, even if not explicitly tested in this trajectory.  

## Execution Checklist  
1. **Inspect** to confirm `output:form_core` and `output:treat_core` are available from starting_stock.  
2. Execute **activate_joint** to generate `output:activate_joint`.  
3. Execute **shape_joint** to generate `output:shape_joint`.  
4. Execute **calibrate_bench** to generate `output:calibrate_bench`.  
5. Execute **assemble_unit** to generate `output:assemble_unit`.  
6. Execute **tune_unit** to generate `output:tune_unit`.  
7. Execute **package_unit** to generate `output:package_unit`.  
8. **Deliver** once all required outputs are confirmed via inspection.  

## Cautions  
- Repeating completed operations (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- Ensure sufficient work_units (minimum 6 required for this sequence) and remaining_calls (minimum 7) before initiating.  
- If `inspect` reveals missing outputs after step 7, do not retry failed steps—this will end the order. Switch to alternative workflows if resources permit.  

Current observations and environment feedback always override this skill.