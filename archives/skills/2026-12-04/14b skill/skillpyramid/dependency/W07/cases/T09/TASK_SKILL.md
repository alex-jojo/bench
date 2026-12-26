# Product Delivery Workflow with Prerequisites  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential manufacturing with prerequisites to produce and deliver a qualified product using the `deliver` tool, ensuring all required outputs are completed in the correct order.  

## Possible Strategies  
Follow the ordered processing sequence: core formation → core treatment → joint shaping → joint activation → assembly → calibration → tuning → packaging → delivery. Use `inspect` after each step to verify output availability and avoid irreversible failures.  

## Retrieved Lessons  
- **sequential-manufacturing-workflow-with-prerequisites**: Ordered processing with dependencies is critical to avoid scrapping the workpiece.  
- **dependency-w07-r09**: Delivery requires completing `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` in sequence.  
- **dependency-w07-r02**: Use `inspect` to confirm outputs like `output:form_core` are available before proceeding.  
- **dependency-w07-r05**: `assemble_unit` depends on prior steps (`treat_core`, `form_core`, `activate_joint`, `shape_joint`).  
- **dependency-w07-r10**: Final delivery requires all six processing steps and consumes 6 work units.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm no prior outputs are present (as per `starting_stock`).  
2. **Form Core**: Run `form_core` (consumes 1 work unit).  
3. **Inspect**: Confirm `output:form_core` is available.  
4. **Treat Core**: Run `treat_core` (consumes 1 work unit).  
5. **Inspect**: Confirm `output:treat_core` is available.  
6. **Shape Joint**: Run `shape_joint` (consumes 1 work unit).  
7. **Inspect**: Confirm `output:shape_joint` is available.  
8. **Activate Joint**: Run `activate_joint` (consumes 1 work unit).  
9. **Inspect**: Confirm `output:activate_joint` is available.  
10. **Assemble Unit**: Run `assemble_unit` (consumes 1 work unit).  
11. **Inspect**: Confirm `output:assemble_unit` is available.  
12. **Calibrate Bench**: Run `calibrate_bench` (consumes 1 work unit).  
13. **Inspect**: Confirm `output:calibrate_bench` is available.  
14. **Tune Unit**: Run `tune_unit` (consumes 1 work unit).  
15. **Inspect**: Confirm `output:tune_unit` is available.  
16. **Package Unit**: Run `package_unit` (consumes 1 work unit).  
17. **Inspect**: Confirm `output:package_unit` is available.  
18. **Deliver**: Use `deliver` to submit the product (no work unit cost).  

## Cautions  
- **Strict Order**: Repeating or skipping steps (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- **Resource Limits**: Ensure at least 6 work units remain before starting processing steps.  
- **Verification**: Always use `inspect` after each step to confirm outputs are available.  
- **Submission**: `deliver` is valid only after all six processing steps and their outputs are confirmed.  
- **No Reordering**: Operations like `calibrate_bench` must follow `assemble_unit` as per acceptance rules.  

Current observations and environment feedback always override this skill.