# Product Assembly and Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble and deliver a qualified product using pre-treated core components, following a sequence of assembly, tuning, and packaging steps.  

## Possible Strategies  
Leverage pre-existing `form_core` and `treat_core` outputs, execute sequential steps (`assemble_unit`, `tune_unit`, `package_unit`), and finalize delivery using the `deliver` tool.  

## Retrieved Lessons  
- **sequential-product-assembly-delivery**: Provides a general sequence for core preparation, joint processing, and delivery.  
- **dependency-w07-r08**: Confirms that `assemble_unit`, `tune_unit`, and `package_unit` are required for delivery, though `calibrate_bench` may be optional in this context.  
- **dependency-w07-r01**: Validates that `treat_core` and `form_core` are sufficient prerequisites for assembly when already present in starting stock.  

## Execution Checklist  
1. **Inspect** to confirm `form_core` and `treat_core` are present in starting stock.  
2. **Execute `assemble_unit`** to create the base product structure (requires 1 work unit).  
3. **Execute `tune_unit`** for quality refinement (requires 1 work unit).  
4. **Execute `package_unit`** to prepare the product for delivery (requires 1 work unit).  
5. **Verify all required outputs** (`form_core`, `treat_core`, `assemble_unit`, `tune_unit`, `package_unit`) are present via `inspect`.  
6. **Submit via `deliver`** when all conditions are met (costs 0 work units).  

## Cautions  
- Avoid repeating completed operations (e.g., re-running `assemble_unit` after success) to prevent workpiece scrapping.  
- Ensure sufficient work units (24 available initially) for all steps; each processing step consumes 1 unit.  
- If `calibrate_bench` or joint-related steps (`shape_joint`, `activate_joint`) are required by the delivery acceptance rule, they must be added to the workflow. This skill assumes they are not needed based on current context.  
- Always confirm `deliver` is the correct submission tool for this target; use `finish_work_order` if required by alternative rules.  

Current observations and environment feedback always override this skill.