# Sequential Assembly and Delivery for Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute required processing steps in order to produce and deliver a qualified product, leveraging pre-supplied outputs and ensuring all intermediate results are validated.

## Possible Strategies
1. **Form the core** using the pre-supplied treated core to generate the formed core output.  
2. **Assemble the unit** using the formed core and other available resources.  
3. **Shape the joint** to prepare it for activation.  
4. **Activate the joint** to finalize its state.  
5. **Package the unit** to ready it for delivery.  
6. **Submit the product** via `deliver` once all outputs meet acceptance criteria.  

## Retrieved Lessons
- **Sequential Processing for Product Manufacturing**: Ensure steps are executed in order, reusing pre-supplied outputs where possible.  
- **Dependency-w08-r02**: The `form_core` tool is critical to generate the `output:form_core` required for `assemble_unit`.  
- **Dependency-w08-r08**: All outputs (e.g., `form_core`, `assemble_unit`, `package_unit`) must be present for successful delivery.  

## Execution Checklist
1. **Check available outputs**: Confirm `treat_core` is present (pre-supplied).  
2. **Execute `form_core`**: Produces `output:form_core` (required for `assemble_unit`).  
3. **Execute `assemble_unit`**: Uses `form_core` to generate `output:assemble_unit`.  
4. **Execute `shape_joint`**: Produces `output:shape_joint` (required for `activate_joint`).  
5. **Execute `activate_joint`**: Uses `shape_joint` to generate `output:activate_joint`.  
6. **Execute `package_unit`**: Uses `activate_joint` to generate `output:package_unit`.  
7. **Inspect**: Verify all outputs (`form_core`, `assemble_unit`, `shape_joint`, `activate_joint`, `package_unit`) are present.  
8. **Submit**: Use `deliver` to finalize delivery when all outputs are validated.  

## Cautions
- **Resource management**: Each processing step consumes 1 work unit. Monitor remaining work units (24) and calls (32) to avoid exhaustion.  
- **No redundant steps**: Do not reprocess completed operations (e.g., `treat_core` is already present).  
- **Order dependency**: `form_core` must precede `assemble_unit`; `shape_joint` must precede `activate_joint`.  
- **Final validation**: Use `inspect` to confirm all required outputs are available before submission.  

Current observations and environment feedback always override this skill.