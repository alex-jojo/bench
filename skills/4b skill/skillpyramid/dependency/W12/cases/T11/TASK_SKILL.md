# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for applying tools in a specific sequence to generate and deliver a qualified product, adhering to acceptance criteria.

## Possible Strategies
1. **Execute prerequisite tools** to generate intermediate outputs (e.g., shape_joint → activate_joint → assemble_unit).  
2. **Apply sequential processing steps** in order, ensuring each output is available before the next step (e.g., assemble_unit → tune_unit → package_unit).  
3. **Verify all required outputs** are present via inspection.  
4. **Submit the final product** using `deliver` after meeting acceptance criteria.  

## Retrieved Lessons
- **product-delivery-process**: Enforces sequential output dependencies and submission via `deliver`.  
- **sequential-processing-workflow**: Requires strict step-order enforcement to avoid irreversible failures.  
- **dependency-w12-r02**: Confirms `form_core` is not needed as `formed_core` is pre-supplied.  
- **dependency-w12-r05**: Validates that all required outputs (e.g., `assemble_unit`, `package_unit`) must be completed for delivery.  

## Execution Checklist
1. **Check availability**: Ensure `treated_core` (starting_stock) is present.  
2. **Run shape_joint**: Use `treated_core` to produce `shaped_joint`.  
3. **Run activate_joint**: Use `shaped_joint` to produce `activate_joint`.  
4. **Run assemble_unit**: Use `formed_core` (starting_stock) and `activate_joint` to produce `assemble_unit`.  
5. **Run tune_unit**: Use `assemble_unit` to produce `tune_unit`.  
6. **Run package_unit**: Use `assemble_unit` and `tune_unit` to produce `package_unit`.  
7. **Verify outputs**: Confirm `package_unit` is available in `available_outputs`.  
8. **Submit delivery**: Use `deliver` to finalize the product.  

## Cautions
- **Do not repeat completed operations**: Reusing already-produced outputs (e.g., `formed_core`) is unnecessary.  
- **Verify prerequisites**: Ensure all inputs (e.g., `treated_core`, `formed_core`) are available before processing.  
- **Conserve work units**: Final delivery steps (e.g., `deliver`) cost zero units, so prioritize them for submission.  
- **Avoid reordering**: Independent operations (e.g., `calibrate_bench`) may be reordered, but this skill enforces strict sequential processing.  

Current observations and environment feedback always override this skill.