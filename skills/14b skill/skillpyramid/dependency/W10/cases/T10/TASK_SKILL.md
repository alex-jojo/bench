# Product Assembly and Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product Assembly and Delivery when the treated core is already present but other required outputs are missing.  

## Possible Strategies  
Verify existing treated core output, execute missing core-formation dependencies, sequence assembly operations in compliance with processing rules, execute packaging and calibration as needed, validate all delivery prerequisites through inspection, then submit via delivery tool.  

## Retrieved Lessons  
- **core-formation-and-assembly-prerequisites**: Provides foundation for required core processing steps (form_core and assemble_unit).  
- **dependency-w10-r08**: Establishes product delivery workflow with prerequisite reuse patterns (activate_joint, shape_joint, calibrate_bench, tune_unit, package_unit).  
- **dependency-w10-r20**: Guides assembly and calibration sequencing while highlighting the need to inspect for missing outputs.  

## Execution Checklist  
1. Confirm `output:treat_core` is present from starting stock (already provided).  
2. Execute [reuse skill: core-formation-and-assembly-prerequisites] to generate `output:form_core` and `output:assemble_unit` if not already present.  
3. Run `activate_joint` to produce `output:activate_joint`.  
4. Run `shape_joint` to produce `output:shape_joint`.  
5. Run `calibrate_bench` to produce `output:calibrate_bench`.  
6. Run `tune_unit` to produce `output:tune_unit`.  
7. Run `package_unit` to produce `output:package_unit`.  
8. Use `inspect` to confirm all required outputs (`output:form_core`, `output:assemble_unit`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are present.  
9. Submit via `deliver` once all delivery prerequisites are satisfied.  

## Cautions  
- Must avoid repeating already-completed operations (e.g., re-running `form_core` or `treat_core`).  
- Strictly follow processing order rules to prevent scrapping the workpiece.  
- Work units and call limits require efficient operation sequencing.  
- Delivery can only occur after all acceptance rules are satisfied (inspect to confirm completeness).  
- If `deliver` fails, inspect for missing outputs (e.g., `package_unit` may be required).  

Current observations and environment feedback always override this skill.