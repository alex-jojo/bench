# Product-Vela Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product-assembly for a qualified product-vela, requiring core treatment, joint activation, assembly, tuning, and packaging in sequence.  

## Possible Strategies  
Derive from product-assembly-delivery-workflow pattern, requiring core treatment (`treat_core`, `form_core`), joint activation (`activate_joint`, `shape_joint`), assembly (`assemble_unit`), tuning (`tune_unit`), and packaging (`package_unit`) in sequence. Ensure all required outputs are completed before submission.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Composing core treatment, joint activation, calibration, assembly, tuning, and packaging into a unified schema.  
- **dependency-w06-r19**: Product-Vela Assembly Workflow with starting_stock validation; prior failures indicated missing outputs like `package_unit` or `tune_unit`.  
- **dependency-w06-r06**: Handling required_output and starting_stock parameters; confirmed `shape_joint` and `calibrate_bench` are necessary for acceptance.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm no prior outputs are present (as per `starting_stock`).  
2. **Activate Joint**: Execute `activate_joint` to produce `output:activate_joint`.  
3. **Shape Joint**: Use `shape_joint` (requires `output:activate_joint`).  
4. **Treat Core**: Execute `treat_core` to produce `output:treat_core`.  
5. **Form Core**: Execute `form_core` (requires `output:treat_core`).  
6. **Assemble Unit**: Run `assemble_unit` (requires all prior outputs: `treat_core`, `form_core`, `shape_joint`, `activate_joint`).  
7. **Tune Unit**: Execute `tune_unit` (post-assembly tuning).  
8. **Package Unit**: Run `package_unit` (final preparation).  
9. **Inspect**: Use `inspect` to confirm all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are in `available_outputs`.  
10. **Submit**: Use `finish_work_order` to submit the product-vela target.  

## Cautions  
- Avoid repeating operations (e.g., `form_core` if `treat_core` is already invalidated).  
- Verify prerequisite outputs before processing (e.g., `shape_joint` requires `activate_joint`).  
- Monitor work_units to prevent exhaustion (24 units available; 7 steps will use 7 units).  
- If `inspect` reveals missing outputs, adjust the sequence or add missing steps (e.g., `calibrate_bench` if required by acceptance rules).  

Current observations and environment feedback always override this skill.