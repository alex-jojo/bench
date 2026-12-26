# Product-Luma Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product-assembly workflow for producing a qualified product-luma, leveraging pre-present activated joint and treated core outputs.  

## Possible Strategies  
Follow the sequential-prerequisite-fulfillment pattern: validate starting stock, execute assembly, tuning, and packaging steps in order, then submit via `finish_work_order`.  

## Retrieved Lessons  
- **sequential-prerequisite-fulfillment-for-product-assembly**: Confirms ordered output validation is critical for product acceptance.  
- **dependency-w09-r05**: Highlights that when treated core is pre-present, `assemble_unit` is required for product-luma.  
- **dependency-w09-r10**: Emphasizes that delivery sequences require all acceptance-rule outputs to be completed.  

## Execution Checklist  
1. **Inspect** to confirm `output:activate_joint` and `output:treat_core` are in starting_stock.  
2. **Assemble unit** via `assemble_unit` to generate `output:assemble_unit`.  
3. **Tune unit** via `tune_unit` to generate `output:tune_unit`.  
4. **Package unit** via `package_unit` to generate `output:package_unit`.  
5. **Submit** via `finish_work_order` after confirming all required outputs are in `available_outputs`.  

## Cautions  
- Avoid re-running completed steps (e.g., `form_core` is not needed here as `treat_core` is pre-present).  
- Ensure `work_units` suffice for all operations (24 units available; 3 steps × 1 unit each = 3 units used).  
- Verify `product-luma` acceptance rules explicitly require `assemble_unit`, `tune_unit`, and `package_unit` outputs.  

Current observations and environment feedback always override this skill.