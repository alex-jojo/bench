# Product Core Assembly and Delivery  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product delivery with partial processing when treated core and formed core outputs are pre-stocked.  

## Possible Strategies  
Leverage pre-stocked core outputs to minimize processing steps, sequence remaining assembly operations in optimal order, and finalize with delivery submission.  

## Retrieved Lessons  
- **dependency-w05-r10**: Confirms that `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` are required for delivery when `form_core` and `treat_core` are already present.  
- **product-assembly-delivery-workflow**: Emphasizes sequential dependencies and verification of all required outputs before submission.  
- **dependency-w05-r02**: Validates that `form_core` is not required if its output is already present in starting stock.  

## Execution Checklist  
1. **Inspect** to confirm available outputs and verify that `treat_core`, `form_core` are present, and identify missing prerequisites (e.g., `calibrate_bench`).  
2. **Run `calibrate_bench`** if `output:calibrate_bench` is not available.  
3. **Run `assemble_unit`** to produce `output:assemble_unit`.  
4. **Run `tune_unit`** to produce `output:tune_unit`.  
5. **Run `package_unit`** to produce `output:package_unit`.  
6. **Deliver** the product using the `deliver` tool once all required outputs are present.  

## Cautions  
- Avoid reprocessing `treat_core` or `form_core` (already present in starting stock) to prevent scrapping the workpiece.  
- Ensure sufficient work units (24 available) for remaining steps.  
- Respect single-use processing constraints: repeating any operation after completion ends the order.  

Current observations and environment feedback always override this skill.