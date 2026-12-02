# Product Delivery Assembly Path  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product-assembly-delivery workflow requiring sequential processing of joints, calibration, assembly, tuning, and packaging to meet delivery acceptance rules.  

## Possible Strategies  
Follow the required processing sequence:  
1. Shape joint → Calibrate bench → Assemble unit → Tune unit → Package unit → Deliver  
2. Verify all delivery prerequisites (assemble_unit, tune_unit, package_unit) via inspection after each step  
3. Use pre-existing treated_core and formed_core from starting_stock  

## Retrieved Lessons  
- **product-assembly-sequential-workflow**: Confirmed that `shape_joint` must precede `calibrate_bench`, and all intermediate outputs (`assemble_unit`, `tune_unit`, `package_unit`) are required for delivery.  
- **dependency-w02-r08**: Starting_stock already includes `treat_core` and `form_core`, eliminating the need to generate them.  
- **dependency-w02-r02**: Inspection confirms output availability before proceeding to subsequent steps.  

## Execution Checklist  
1. **Check Starting Stock**: Confirm `treat_core` and `form_core` are present (already true per task instruction).  
2. **Run shape_joint**: Produces `output:shape_joint` (required for calibration).  
3. **Inspect**: Verify `output:shape_joint` is available.  
4. **Run calibrate_bench**: Produces `output:calibrate_bench` (required for assembly).  
5. **Inspect**: Verify `output:calibrate_bench` is available.  
6. **Run assemble_unit**: Produces `output:assemble_unit` (required for tuning).  
7. **Inspect**: Verify `output:assemble_unit` is available.  
8. **Run tune_unit**: Produces `output:tune_unit` (required for packaging).  
9. **Inspect**: Verify `output:tune_unit` is available.  
10. **Run package_unit**: Produces `output:package_unit` (required for delivery).  
11. **Inspect**: Verify `output:package_unit` is available.  
12. **Deliver**: Submit via `deliver` tool when all delivery prerequisites are met.  

## Cautions  
- Repeating any operation (e.g., re-running `shape_joint`) will scrap the workpiece.  
- Ensure `work_units` (currently 24) are sufficient for all steps (5 steps × 1 unit each).  
- Inspection is critical to confirm outputs before proceeding; skipping it risks submission failures.  
- Do not use `finish_work_order`—the submission tool is explicitly `deliver`.  

Current observations and environment feedback always override this skill.