# Product-Vela Core Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Execute core formation, joint processing, and assembly steps required to produce a qualified product-vela, ensuring all acceptance rule outputs are generated.  

## Possible Strategies  
Sequence core formation and treatment, followed by joint shaping and activation, unit assembly with calibration, tuning, packaging, and final submission. Reuse intermediate outputs to minimize work unit consumption.  

## Retrieved Lessons  
- **core-formation-and-assembly-prerequisites**: Establishes foundational core processing sequence (form_core → assemble_unit).  
- **dependency-w10-r19**: Confirms treat_core is prerequisite for assembly, and missing outputs like package_unit may cause delivery rejection.  
- **dependency-w10-r06**: Demonstrates product-vela acceptance requires shape_joint, calibrate_bench, and output verification before submission.  

## Execution Checklist  
1. **Form Core**: Run `form_core` to produce `output:form_core` (required for all downstream steps).  
2. **Treat Core**: Run `treat_core` to produce `output:treat_core` (prerequisite for assembly).  
3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.  
4. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.  
5. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` (requires `output:form_core` and `output:treat_core`).  
6. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.  
7. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.  
8. **Package Unit**: Run `package_unit` to produce `output:package_unit` (critical for delivery acceptance).  
9. **Inspect**: Use `inspect` to confirm all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.  
10. **Submit**: Use `finish_work_order` to submit the product once all outputs are verified.  

## Cautions  
- Strictly follow processing order: Repeating or skipping steps (e.g., re-running `form_core`) will scrap the workpiece.  
- Verify outputs after each step using `inspect` to avoid proceeding with missing prerequisites.  
- `package_unit` is critical for delivery acceptance (omission causes rejection, as seen in dependency-w10-r20).  
- Work units are limited (24 available); prioritize steps that directly contribute to acceptance rule outputs.  

Current observations and environment feedback always override this skill.