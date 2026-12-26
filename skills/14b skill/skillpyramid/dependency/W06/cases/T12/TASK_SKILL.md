# Product-Vela Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble, tune, and package product-vela components using pre-supplied activated joint and treated core outputs, ensuring all required intermediate outputs are completed for submission.  

## Possible Strategies  
1. Execute shape_joint, calibrate_bench, assemble_unit, tune_unit, and package_unit in sequence to generate required outputs.  
2. Verify all outputs via inspection before submission.  
3. Submit via `finish_work_order` only when all required outputs are confirmed.  

## Retrieved Lessons  
- **form-core-output**: Core formation and treatment are prerequisites for assembly, but these are already present in starting_stock.  
- **dependency-w06-r10**: Core-processing sequences require ordered assembly and tuning; shape_joint and calibrate_bench are critical for structural and operational interfaces.  
- **dependency-w06-r20**: Qualified product delivery requires full packaging and submission via `finish_work_order` after all outputs are confirmed.  

## Execution Checklist  
1. **Execute `shape_joint`** to produce `output:shape_joint` (requires 1 work unit).  
2. **Execute `calibrate_bench`** to produce `output:calibrate_bench` (requires 1 work unit).  
3. **Execute `assemble_unit`** to produce `output:assemble_unit` (requires 1 work unit).  
4. **Execute `tune_unit`** to produce `output:tune_unit` (requires 1 work unit).  
5. **Execute `package_unit`** to produce `output:package_unit` (requires 1 work unit).  
6. **Inspect** to confirm availability of `output:shape_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:tune_unit`, and `output:package_unit` (free action).  
7. **Submit via `finish_work_order`** only when all required outputs are confirmed (free action).  

## Cautions  
- Repeating any completed operation (e.g., re-running `shape_joint`) will permanently scrap the workpiece.  
- Ensure sufficient work units (5 total required for steps 1–5) are available before execution.  
- Verify all outputs are present via inspection before submission to avoid premature or invalid delivery attempts.  

Current observations and environment feedback always override this skill.