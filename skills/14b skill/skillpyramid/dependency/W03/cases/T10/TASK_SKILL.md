# Product Delivery with Pre-Present Treated Core  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product delivery when the treated core is already available in the starting stock, requiring sequential assembly, tuning, and packaging steps to qualify the product for delivery.  

## Possible Strategies  
1. Confirm the treated core is available (already present per starting stock).  
2. Execute `assemble_unit` to generate `output:assemble_unit`.  
3. Execute `tune_unit` to generate `output:tune_unit`.  
4. Execute `package_unit` to generate `output:package_unit`.  
5. Submit via `deliver` once all required outputs are completed.  

## Retrieved Lessons  
- **dependency-w03-r18**: Core processing workflows for product qualification require sequential assembly, tuning, and packaging steps to meet acceptance rules.  
- **dependency-w03-r19**: Joint processing integration with core treatment may involve `assemble_unit` as a critical step for product qualification.  
- **dependency-w03-r09**: Assembly (`assemble_unit`) is explicitly required for qualified product delivery, even if other steps (e.g., `shape_joint`) are not explicitly mentioned in the current task.  

## Execution Checklist  
1. **Confirm Treated Core Availability**:  
   - Verify `output:treat_core` is present in starting stock (confirmed by initial observation).  
   - Use `inspect` to confirm no prior operations have been repeated.  

2. **Execute Assemble Unit**:  
   - Run `assemble_unit` to produce `output:assemble_unit`.  
   - Ensure work units are sufficient (current: 24, cost: 1).  

3. **Execute Tune Unit**:  
   - Run `tune_unit` to produce `output:tune_unit`.  
   - Ensure no prior operations (e.g., `form_core`) are missing, though not explicitly required here.  

4. **Execute Package Unit**:  
   - Run `package_unit` to produce `output:package_unit`.  
   - Confirm no resource exhaustion (work units ≥ 1).  

5. **Submit via Deliver**:  
   - Use `deliver` to submit the product once all outputs (`assemble_unit`, `tune_unit`, `package_unit`) are available.  
   - Ensure no prior operations are repeated (risk of scrapping the workpiece).  

## Cautions  
- **Avoid Repeating Operations**: Reusing completed operations (e.g., `treat_core`) permanently scraps the workpiece.  
- **Work Unit Constraints**: Ensure sufficient work units (current: 24) for all processing steps.  
- **Verify Deliver Compatibility**: Confirm `deliver` is the correct submission tool for the qualified product (as per initial observation).  
- **Missing Dependencies**: If `assemble_unit` or `package_unit` are not explicitly required by the product’s acceptance rule, this skill may fail. Re-evaluate using `inspect` if delivery is rejected.  

Current observations and environment feedback always override this skill.