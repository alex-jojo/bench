# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-delivery task to produce and deliver one qualified product by sequentially executing core/joint processing, assembly, tuning, packaging, and delivery acceptance.  

## Possible Strategies  
Follow the sequential workflow:  
1. Process core components (form_core → treat_core)  
2. Prepare joints (activate_joint → shape_joint)  
3. Assemble unit (assemble_unit)  
4. Tune and package (tune_unit → package_unit)  
5. Verify all delivery requirements via inspect  
6. Submit using deliver tool when all outputs are complete  

## Retrieved Lessons  
- **product-assembly-workflow**: Core/joint processing must precede assembly; all outputs (activate_joint, shape_joint, assemble_unit, tune_unit, package_unit) are required for delivery.  
- **dependency-w04-r10**: Delivery requires sequential completion of joint activation, shaping, assembly, tuning, and packaging.  
- **dependency-w04-r08**: Reuse pre-existing outputs (e.g., form_core, treat_core) if available in starting_stock to avoid redundant processing.  

## Execution Checklist  
1. **Form Core**: Execute `form_core` to generate `output:form_core` (required for core treatment).  
2. **Treat Core**: Execute `treat_core` to generate `output:treat_core` (required for assembly).  
3. **Activate Joint**: Execute `activate_joint` to generate `output:activate_joint` (prerequisite for shaping).  
4. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint` (required for assembly).  
5. **Assemble Unit**: Execute `assemble_unit` to generate `output:assemble_unit` (requires all prior core/joint outputs).  
6. **Tune Unit**: Execute `tune_unit` to generate `output:tune_unit` (required for packaging).  
7. **Package Unit**: Execute `package_unit` to generate `output:package_unit` (final preparation for delivery).  
8. **Verify Outputs**: Use `inspect` to confirm availability of all required outputs: `output:form_core`, `output:treat_core`, `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`.  
9. **Submit for Delivery**: Execute `deliver` only when all outputs are confirmed.  

## Cautions  
- Repeating completed operations (e.g., re-running `activate_joint`) will permanently scrap the workpiece.  
- Monitor work unit consumption: Each processing step costs 1 work unit, and 24 units are available.  
- Ensure all delivery acceptance rules are satisfied before submission (inspect confirms required outputs).  
- If starting_stock includes pre-processed outputs (e.g., `form_core`, `treat_core`), skip redundant steps to conserve resources.  
- Delivery fails if any required output is missing; verify via `inspect` before final submission.  

Current observations and environment feedback always override this skill.