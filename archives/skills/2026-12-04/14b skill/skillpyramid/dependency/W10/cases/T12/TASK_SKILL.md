# Product-Luma Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble and package a qualified product-luma using pre-existing activated joint and treated core outputs, ensuring all required intermediate steps are completed.  

## Possible Strategies  
1. Verify availability of pre-existing activated joint and treated core outputs.  
2. Execute `assemble_unit` to create the base product structure.  
3. Execute `package_unit` to finalize the product-luma.  
4. Submit via `finish_work_order` once all required outputs are confirmed.  

## Retrieved Lessons  
- **core-formation-and-assembly-prerequisites**: Ensures foundational outputs like `form_core` and `assemble_unit` are available, though not explicitly required here.  
- **dependency-w10-r05**: Confirms that `form_core` and `assemble_unit` are prerequisites for product-luma, but this task assumes `assemble_unit` is generated via this workflow.  
- **dependency-w10-r18**: Highlights the importance of reusing pre-existing outputs (e.g., activated joint) to avoid redundant processing.  

## Execution Checklist  
1. **Verify Pre-Existing Outputs**:  
   - Confirm `output:activate_joint` and `output:treat_core` are present in `available_outputs` (as stated in starting_stock).  
   - Use `inspect` to validate these outputs and remaining work_units (minimum 24 units available).  

2. **Execute Assembly**:  
   - Run `assemble_unit` to produce `output:assemble_unit`.  
   - Ensure this step is completed before packaging.  

3. **Finalize Packaging**:  
   - Run `package_unit` to produce `output:package_unit`.  
   - Confirm this output is present in `available_outputs`.  

4. **Submit Product**:  
   - Use `finish_work_order` to submit the product-luma once all required outputs (`output:assemble_unit`, `output:package_unit`, `output:activate_joint`, `output:treat_core`) are confirmed.  

## Cautions  
- **Avoid Redundant Processing**: Do not re-run `activate_joint` or `treat_core` as they are already present in the starting_stock.  
- **Work Unit Constraints**: Ensure at least 2 work units remain for `assemble_unit` and `package_unit` (total 24 units available initially).  
- **Submission Validation**: Only use `finish_work_order` if all required outputs are present; otherwise, re-inspect and resolve missing steps.  

Current observations and environment feedback always override this skill.