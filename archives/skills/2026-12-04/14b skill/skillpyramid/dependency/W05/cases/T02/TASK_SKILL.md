# Product-Vela Assembly Sequence with Prerequisite Validation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a product-vela by executing core formation, joint processing, unit assembly, and packaging steps in sequence, ensuring all prerequisites are validated before proceeding.  

## Possible Strategies  
Sequence core formation (`form_core`, `treat_core`), joint shaping (`shape_joint`, `activate_joint`), unit assembly (`assemble_unit`, `tune_unit`), packaging (`package_unit`), and final submission via `finish_work_order`, with prerequisite validation checks at each step.  

## Retrieved Lessons  
- **dependency-w05-r19**: Confirms `treat_core`, `form_core`, `shape_joint`, and `assemble_unit` are required but insufficient for product-vela; additional steps like `tune_unit` or `package_unit` may be needed.  
- **dependency-w05-r06**: Highlights the need to validate starting_stock and ensure `output:calibrate_bench` is available via inspection before submission.  
- **dependency-w05-r08**: Demonstrates that `package_unit`, `tune_unit`, and `calibrate_bench` may be required in sequence for delivery, though `finish_work_order` is the submission tool here.  

## Execution Checklist  
1. **Validate prerequisites** using [reuse skill: core-formation-prerequisite-validation] before executing `treat_core` or `form_core`.  
2. **Execute `treat_core`** to produce `output:treat_core`.  
3. **Execute `form_core`** to produce `output:form_core`.  
4. **Validate prerequisites** again before `shape_joint`.  
5. **Execute `shape_joint`** to produce `output:shape_joint`.  
6. **Execute `activate_joint`** to produce `output:activate_joint`.  
7. **Validate prerequisites** before `assemble_unit`.  
8. **Execute `assemble_unit`** to produce `output:assemble_unit`.  
9. **Validate prerequisites** before `tune_unit` and `package_unit`.  
10. **Execute `tune_unit`** to produce `output:tune_unit`.  
11. **Execute `package_unit`** to produce `output:package_unit`.  
12. **Use `inspect`** to confirm all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are in `available_outputs`.  
13. **Submit via `finish_work_order`** only after all outputs are confirmed.  

## Cautions  
- Repeating any operation (e.g., re-running `treat_core`) will scrap the workpiece and end the order.  
- Skipping prerequisite validation guarantees failure for dependent operations.  
- Work units (24 available) and calls (32 remaining) are limited; prioritize steps that directly contribute to `product-vela`.  
- If `inspect` reveals missing outputs, revalidate prerequisites and retry the affected step.  

Current observations and environment feedback always override this skill.