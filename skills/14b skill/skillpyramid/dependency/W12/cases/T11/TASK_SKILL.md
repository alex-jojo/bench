# Product Delivery Core-Joint Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-product-delivery: Produce and deliver a qualified product by completing required processing steps and leveraging pre-existing core outputs.  

## Possible Strategies  
1. **Leverage Starting Stock**: Use pre-existing `output:treat_core` and `output:form_core` to avoid redundant processing.  
2. **Sequence Critical Operations**: Execute joint shaping (`shape_joint`), fixture calibration (`calibrate_bench`), unit tuning (`tune_unit`), assembly (`assemble_unit`), and packaging (`package_unit`) in order.  
3. **Finalize with Delivery**: Submit via `deliver` only after all acceptance rule outputs are validated.  

## Retrieved Lessons  
- **Core Processing Validation**: Reuse `core-treatment-activation-validation` to confirm prerequisites (e.g., `output:activate_joint` if needed).  
- **Work Unit Efficiency**: Prioritize steps that minimize calls and work unit consumption (e.g., skipping redundant `form_core` if already present).  
- **Dependency Management**: Ensure `calibrate_bench` and `tune_unit` precede `package_unit` to meet delivery prerequisites.  

## Execution Checklist  
1. **Inspect Starting Stock**: Confirm `output:treat_core` and `output:form_core` are present (no action required).  
2. **Complete Missing Joint Processing**:  
   - If `output:shape_joint` is missing, execute `shape_joint`.  
   - If `output:activate_joint` is missing, execute `activate_joint` (if required by acceptance rules).  
3. **Assemble and Tune Units**:  
   - Execute `assemble_unit` to produce `output:assemble_unit`.  
   - Execute `tune_unit` to produce `output:tune_unit`.  
4. **Calibrate and Package**:  
   - Execute `calibrate_bench` to produce `output:calibrate_bench`.  
   - Execute `package_unit` to produce `output:package_unit`.  
5. **Verify All Outputs**: Use `inspect` to confirm availability of `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit`.  
6. **Submit for Delivery**: Use `deliver` to finalize product delivery.  

## Cautions  
- **Avoid Repeating Steps**: Re-executing completed operations (e.g., `form_core`) will scrap the workpiece.  
- **Validate Acceptance Rules**: Ensure all required outputs (e.g., `output:package_unit`) are present before submission.  
- **Monitor Work Units**: Use 24 work units efficiently—each processing step consumes 1 unit.  

Current observations and environment feedback always override this skill.