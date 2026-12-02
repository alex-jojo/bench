# Product-orion Delivery Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow to produce and deliver a qualified product-orion by executing required tools in sequence, leveraging pre-supplied outputs and minimizing calls.

## Possible Strategies
1. **Leverage pre-supplied outputs**: Use `output:form_core`, `output:shape_joint`, `output:calibrate_bench`, `output:activate_joint`, and `output:treat_core` from starting stock.  
2. **Execute missing steps**: Run `tune_unit` and `package_unit` to fulfill acceptance criteria.  
3. **Submit via `finish_work_order`**: Confirm all required outputs are present before submission.

## Retrieved Lessons
- **product-delivery-process**: Emphasizes sequential processing and required outputs.  
- **sequential-processing-workflow**: Highlights fixed-order tool execution to avoid irreversible failures.  
- **dependency-w12-r07**: Confirms `tune_unit` and `form_core` are critical for assembly.  
- **dependency-w12-r10**: Validates that `deliver` is used only after all outputs are completed.

## Execution Checklist
1. **Verify pre-supplied outputs**:  
   - `output:form_core` (already present)  
   - `output:shape_joint` (already present)  
   - `output:calibrate_bench` (already present)  
   - `output:activate_joint` (already present)  
   - `output:treat_core` (already present)  
   - `output:assemble_unit` (already present)  

2. **Run missing steps**:  
   - **tune_unit**: Execute to generate `output:tune_unit` (required for product-orion).  
   - **package_unit**: Execute to generate `output:package_unit` (final delivery step).  

3. **Inspect and confirm**:  
   - Use `inspect` to verify all required outputs (`output:package_unit`, `output:tune_unit`, and pre-supplied outputs) are in `available_outputs`.  

4. **Submit**:  
   - Use `finish_work_order` to submit the product after meeting acceptance criteria.  

## Cautions
- **No repeated steps**: Skipping `tune_unit` or `package_unit` will fail acceptance.  
- **Order dependency**: `tune_unit` must precede `package_unit`.  
- **Resource constraints**: Ensure work units are sufficient for `tune_unit` and `package_unit` (2 work units required).  
- **Environment feedback**: Always override this skill with current observations (e.g., if `tune_unit` is already completed).  

Current observations and environment feedback always override this skill.