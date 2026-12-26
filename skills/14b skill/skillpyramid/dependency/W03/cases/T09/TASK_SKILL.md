# Product Manufacturing and Delivery  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product Manufacturing and Delivery: Generate all required outputs for a qualified product and submit it for delivery acceptance.  

## Possible Strategies  
Process core and joint components sequentially, assemble them into a unit, verify quality via inspection, then deliver the final product.  

## Retrieved Lessons  
- **dependency-w03-r18**: Core and joint processing (form_core, treat_core, shape_joint, activate_joint) are foundational for product qualification.  
- **dependency-w03-r09**: Assembly sequence requires `assemble_unit` and `package_unit` to meet acceptance rules.  
- **dependency-w03-r08**: Delivery workflow explicitly requires `deliver` after all intermediate outputs are generated.  

## Execution Checklist  
1. **Calibrate Bench**: Use `calibrate_bench` to generate `output:calibrate_bench` (if starting_stock is empty).  
2. **Form Core**: Use `form_core` to generate `output:form_core`.  
3. **Treat Core**: Use `treat_core` to generate `output:treat_core`.  
4. **Shape Joint**: Use `shape_joint` to generate `output:shape_joint`.  
5. **Activate Joint**: Use `activate_joint` to generate `output:activate_joint`.  
6. **Assemble Unit**: Use `assemble_unit` to generate `output:assemble_unit`.  
7. **Tune Unit**: Use `tune_unit` to generate `output:tune_unit`.  
8. **Package Unit**: Use `package_unit` to generate `output:package_unit`.  
9. **Deliver**: Use `deliver` to submit the product for delivery acceptance.  

## Cautions  
- Ensure no processing steps are repeated (single-use operations).  
- Verify all prerequisites (e.g., `output:calibrate_bench`) before assembly.  
- Monitor work_units to avoid exhausting resources mid-process.  
- If `deliver` fails, inspect available_outputs to confirm all required outputs are present.  

Current observations and environment feedback always override this skill.