# Product-Luma Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-assembly task to produce one qualified product-luma product, leveraging pre-existing activated joint and treated core outputs while completing required assembly steps.  

## Possible Strategies  
1. **Verify starting_stock** via inspection to confirm availability of `output:activate_joint` and `output:treat_core`.  
2. **Complete missing steps** in the processing chain:  
   - Execute `shape_joint` (if not already present in available_outputs).  
   - Execute `assemble_unit` (requires `output:shape_joint`).  
   - Execute `calibrate_bench` (likely required for acceptance).  
3. **Submit** using `finish_work_order` only when all acceptance criteria are satisfied.  

## Retrieved Lessons  
- **dependency-w10-r19**: Confirms that `shape_joint` and `assemble_unit` are part of the required processing chain for product-vela, implying similar dependencies for product-luma.  
- **dependency-w10-r18**: Highlights that core treatment, joint shaping, and core forming are insufficient for product-luma acceptance, necessitating additional steps like `calibrate_bench`.  
- **manufacturing-workflow-sequential-processing**: Emphasizes ordered execution of interdependent operations (e.g., `shape_joint` → `assemble_unit` → `calibrate_bench`).  

## Execution Checklist  
1. **Inspect** to confirm available_outputs:  
   - Ensure `output:activate_joint` and `output:treat_core` are present (as per starting_stock).  
   - Check if `output:shape_joint` is already available (if not, execute `shape_joint`).  
2. **Execute missing operations**:  
   - If `output:shape_joint` is missing, run `shape_joint` (costs 1 work unit, 1 call).  
   - Run `assemble_unit` (requires `output:shape_joint`; costs 1 work unit, 1 call).  
   - Run `calibrate_bench` (costs 1 work unit, 1 call).  
3. **Verify completion**:  
   - Use `inspect` to confirm `output:assemble_unit` and `output:calibrate_bench` are present.  
   - Ensure no redundant operations were executed (e.g., avoid repeating `treat_core` or `activate_joint`).  
4. **Submit**:  
   - Use `finish_work_order` to submit product-luma (costs 0 work units, 1 call).  

## Cautions  
- **Avoid redundant processing**: Repeating `treat_core` or `activate_joint` will scrap the workpiece.  
- **Work unit constraints**: Ensure sufficient work_units (24 available) for required steps (`shape_joint`, `assemble_unit`, `calibrate_bench`).  
- **Submission tool compatibility**: Confirm `finish_work_order` is the correct tool for product-luma acceptance (as per initial_observation).  
- **Order dependencies**: `assemble_unit` requires `output:shape_joint`; `calibrate_bench` must be executed after assembly.  

Current observations and environment feedback always override this skill.