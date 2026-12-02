# Product-Nova Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential assembly of product-nova requiring core/joint processing, calibration, and tuning, with strict dependency ordering.  

## Possible Strategies  
Follow the observed sequence:  
1. Confirm starting_stock contains `treated_core`, `activated_joint`, and `formed_core`  
2. Execute `calibrate_bench` (required for assembly readiness)  
3. Execute `shape_joint` (prerequisite for assembly)  
4. Execute `assemble_unit` (requires shaped joint and calibrated fixture)  
5. Execute `tune_unit` (post-assembly processing)  
6. Submit via `finish_work_order` after all outputs are validated  

## Retrieved Lessons  
- **dependency-w02-r09**: Confirmed that `calibrate_bench` must precede assembly, and `shape_joint` is required even with pre-activated joints.  
- **product-assembly-sequential-workflow**: Emphasizes strict order: calibration → joint shaping → assembly → tuning.  
- **sequential-product-assembly-prerequisite-workflow**: Highlights that reusing pre-existing outputs (like `activated_joint`) requires completing dependent steps (e.g., `shape_joint`).  

## Execution Checklist  
1. **Inspect** available_outputs to confirm `treated_core`, `activated_joint`, and `formed_core` are present  
2. **Execute** `calibrate_bench` (consumes 1 work unit)  
3. **Execute** `shape_joint` (consumes 1 work unit; required for assembly)  
4. **Execute** `assemble_unit` (consumes 1 work unit; requires calibrated fixture and shaped joint)  
5. **Execute** `tune_unit` (consumes 1 work unit; post-assembly step)  
6. **Inspect** again to confirm all required outputs are present:  
   - `output:calibrate_bench`  
   - `output:shape_joint`  
   - `output:assemble_unit`  
   - `output:tune_unit`  
7. **Submit** via `finish_work_order` (zero work unit cost)  

## Cautions  
- Do not skip `calibrate_bench` or `shape_joint` even if pre-activated outputs exist in starting_stock.  
- Repeating any step (e.g., re-calibrating) will scrap the workpiece.  
- Limited to 24 work units (4 steps used, 20 remaining) and 32 calls (efficient execution required).  
- If `inspect` shows missing outputs after step 5, verify prerequisites before retrying.  

Current observations and environment feedback always override this skill.