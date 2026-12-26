# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product delivery with sequential prerequisite dependencies, ensuring all required outputs are generated and submission is performed efficiently.  

## Possible Strategies  
Leverage pre-supplied starting_stock components, identify missing dependencies through inspection, execute required processing steps in optimal order (e.g., calibrate_bench → tune_unit → package_unit), and finalize with delivery submission.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Confirms that sequential dependencies (e.g., calibrate_bench before assembly) must be respected, and all acceptance rule outputs must be explicitly generated.  
- **dependency-w05-r10**: Validates that core treatment (`treat_core`), core forming (`form_core`), and joint shaping (`shape_joint`) are prerequisites for downstream steps like calibration and assembly.  
- **dependency-w05-r06**: Highlights resource efficiency (minimizing calls) and confirms that submission via `deliver` requires all intermediate outputs (e.g., `calibrate_bench`, `package_unit`).  

## Execution Checklist  
1. **Inspect** to confirm availability of `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit`.  
   - If `output:calibrate_bench` is missing, execute `calibrate_bench` (costs 1 work unit, 1 call).  
   - If `output:tune_unit` is missing, execute `tune_unit` (costs 1 work unit, 1 call).  
   - If `output:package_unit` is missing, execute `package_unit` (costs 1 work unit, 1 call).  
2. **Deliver** via the `deliver` tool once all required outputs are present.  

## Cautions  
- Repeating completed operations (e.g., `form_core`, `treat_core`) will permanently scrap the workpiece.  
- Ensure `calibrate_bench` is executed before `assemble_unit` if required by unobserved dependencies.  
- Verify all acceptance rule outputs are present via `inspect` before submission to avoid failed delivery attempts.  

Current observations and environment feedback always override this skill.