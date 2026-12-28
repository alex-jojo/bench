# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute a sequential workflow to assemble, tune, and package components using pre-supplied core and joint outputs, culminating in product delivery.

## Possible Strategies
1. **Assemble Components**: Use the pre-supplied treated core and activated joint to run `assemble_unit`.  
2. **Tune Assembly**: Apply `tune_unit` to optimize the assembled unit.  
3. **Package Product**: Run `package_unit` to finalize the product.  
4. **Submit for Delivery**: Use `deliver` to submit the packaged product for acceptance.  

This strategy leverages pre-supplied core and joint outputs (treated_core, activated_joint, formed_core) to minimize redundant processing.

## Retrieved Lessons
- **product-processing-workflow**: Emphasizes sequential tool usage and dependency chains for product validation.  
- **dependency-w04-r08**: Confirms that `assemble_unit`, `tune_unit`, and `package_unit` are critical for delivery, with pre-supplied core/joint outputs reducing required steps.  

## Execution Checklist
1. **Check Prerequisites**:  
   - `treated_core` and `activated_joint` are pre-supplied (starting stock).  
   - `formed_core` is pre-supplied (starting stock).  
2. **Run Assembly**: Execute `assemble_unit` to combine core and joint components.  
3. **Run Tuning**: Execute `tune_unit` to optimize the assembled unit.  
4. **Run Packaging**: Execute `package_unit` to finalize the product.  
5. **Verify Outputs**: Ensure `assemble_unit`, `tune_unit`, and `package_unit` outputs are generated.  
6. **Submit for Delivery**: Use `deliver` to submit the packaged product.  

## Cautions
- Do not repeat completed operations (e.g., re-run `assemble_unit` after it has been executed).  
- Ensure all prerequisite outputs (e.g., `treated_core`, `activated_joint`) are available before proceeding.  
- If `inspect` reveals missing outputs, the workpiece is invalid and the order fails.  
- The `deliver` tool is only valid after all required outputs (`assemble_unit`, `tune_unit`, `package_unit`) are completed.  

Current observations and environment feedback always override this skill.