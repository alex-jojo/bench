# Product-Vela Assembly Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for executing tool-based processing steps in a defined sequence to generate a product-vela deliverable, ensuring all required outputs meet acceptance criteria.

## Possible Strategies
Execute core formation and treatment first, followed by joint shaping and activation, then assembly and packaging to meet product-vela acceptance criteria. Follow the dependency chain strictly to avoid irreversible failures.

## Retrieved Lessons
- **product-assembly-process**: Sequential tool execution and output validation are critical for product-vela assembly.
- **dependency-w06-r03**: Direct activation of the joint may suffice if no other steps are required, but this depends on the acceptance rules.
- **dependency-w06-r07**: Calibration and tuning are part of the standard workflow, though not strictly required for the target output.

## Execution Checklist
1. **Core Preparation**  
   - Run `treat_core` to generate `output:treat_core`.  
   - Run `form_core` to produce `output:form_core` (requires `treat_core`).  

2. **Joint Processing**  
   - Run `activate_joint` to generate `output:activate_joint` (no prerequisites).  
   - Run `shape_joint` to produce `output:shape_joint` (requires `activate_joint`).  

3. **Calibration**  
   - Run `calibrate_bench` to validate fixture alignment (independent operation).  

4. **Assembly**  
   - Run `assemble_unit` to integrate core and joint components (requires `form_core` and `shape_joint`).  

5. **Tuning**  
   - Run `tune_unit` to finalize product adjustments (requires `assemble_unit`).  

6. **Packaging**  
   - Run `package_unit` to prepare the product for delivery (requires `form_core` and `assemble_unit`).  

7. **Submission**  
   - Use `finish_work_order` only when all acceptance rule outputs (`assemble_unit`, `package_unit`) are present in `available_outputs`.  

## Cautions
- **Prerequisite Checks**: Ensure all required outputs are available before proceeding. Missing prerequisites permanently scrap the workpiece.  
- **Work Unit Management**: Avoid redundant operations that consume work units without advancing the process.  
- **Submission Validation**: Only submit when all required outputs are fully generated.  
- **Dependency Conflicts**: If `package_unit` fails (e.g., due to unobserved constraints), re-evaluate the sequence but prioritize core and joint steps first.  

Current observations and environment feedback always override this skill.