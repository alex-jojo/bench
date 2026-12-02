# Product-Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-vela by sequentially processing core and joint components, calibrating fixtures, and completing packaging and delivery steps.

## Possible Strategies
1. **Core Processing**: Use `form_core` and `treat_core` to generate foundational components.  
2. **Joint Preparation**: Activate and shape joints via `activate_joint` → `shape_joint`.  
3. **Calibration**: Run `calibrate_bench` to ensure precision.  
4. **Assembly**: Integrate components with `assemble_unit`.  
5. **Tuning**: Refine the unit with `tune_unit`.  
6. **Packaging**: Package the finished product with `package_unit`.  
7. **Delivery**: Submit via `finish_work_order` after meeting acceptance criteria.  

## Retrieved Lessons
- **Structured Sequential Processing**: Follow the core → joint → calibration → assembly → tuning → packaging chain (product-assembly-pattern).  
- **Resource Management**: Track work units (start: 24) and calls (start: 32) to avoid overuse.  
- **Dependency Validation**: Ensure all outputs (`form_core`, `treat_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are generated in order.  

## Execution Checklist
1. **Form Core**: Run `form_core` (requires no prior outputs).  
2. **Treat Core**: Run `treat_core` (requires `form_core` output).  
3. **Activate Joint**: Run `activate_joint` (no prior outputs needed).  
4. **Shape Joint**: Run `shape_joint` (requires `activate_joint` output).  
5. **Calibrate Bench**: Run `calibrate_bench` (no prior outputs needed).  
6. **Assemble Unit**: Run `assemble_unit` (requires `form_core`, `treat_core`, `shape_joint`, `activate_joint`).  
7. **Tune Unit**: Run `tune_unit` (requires assembled unit output).  
8. **Package Unit**: Run `package_unit` (requires tuned unit output).  
9. **Final Submission**: Run `finish_work_order` (requires all outputs and acceptance criteria).  

## Cautions
- **Order Sensitivity**: Core processing must precede joint shaping; calibration must occur before assembly.  
- **Work Unit Conservation**: Each processing step consumes 1 work unit; avoid redundant operations.  
- **Output Verification**: Use `inspect` to confirm all required outputs (`product-vela`) are present before submission.  
- **Call Efficiency**: Minimize steps by reusing outputs and avoiding unnecessary tool executions.  

Current observations and environment feedback always override this skill.