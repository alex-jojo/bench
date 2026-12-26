# Product-Luma Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential assembly of a product-luma product from unprocessed stock, ensuring all acceptance rules are satisfied through a structured sequence of core formation, joint activation, unit assembly, tuning, and packaging.  

## Possible Strategies  
1. Begin with core formation (`form_core`) to generate the formed core output, as it is explicitly required even if `treat_core` is later needed.  
2. Activate the joint (`activate_joint`) to produce the activated joint output, which is a prerequisite for shaping the joint.  
3. Shape the joint (`shape_joint`) using the activated joint output.  
4. Treat the core (`treat_core`) to produce the treated core output.  
5. Assemble the unit (`assemble_unit`) to prepare the unit for calibration and tuning.  
6. Calibrate the fixture (`calibrate_bench`) to ensure readiness for downstream operations.  
7. Tune the unit (`tune_unit`) to finalize adjustments.  
8. Package the unit (`package_unit`) to prepare for submission.  
9. Submit via `finish_work_order` only after all required outputs are confirmed via inspection.  

## Retrieved Lessons  
- **structured-product-assembly-delivery-workflow**: Confirms the necessity of six sequential processing steps (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) for product qualification, even when starting stock includes pre-processed outputs.  
- **dependency-w09-r05**: Highlights that `form_core` and `assemble_unit` are critical for `product-luma` acceptance, even if `treat_core` is present in starting_stock.  
- **dependency-w09-r09**: Emphasizes strict dependency ordering (e.g., `form_core` before `shape_joint`, `calibrate_bench` before `tune_unit`) and the requirement to use `finish_work_order` for submission when the target is a product-luma.  

## Execution Checklist  
1. **Inspect** to confirm no outputs are present in `available_outputs` (starting_stock is unprocessed).  
2. **Run `form_core`** to produce `output:form_core` (consumes 1 work unit).  
3. **Run `activate_joint`** to produce `output:activate_joint` (consumes 1 work unit).  
4. **Run `shape_joint`** (requires `output:activate_joint`).  
5. **Run `treat_core`** to produce `output:treat_core` (consumes 1 work unit).  
6. **Run `assemble_unit`** to produce `output:assemble_unit` (consumes 1 work unit).  
7. **Run `calibrate_bench`** to produce `output:calibrate_bench` (consumes 1 work unit).  
8. **Run `tune_unit`** to produce `output:tune_unit` (consumes 1 work unit).  
9. **Run `package_unit`** to produce `output:package_unit` (consumes 1 work unit).  
10. **Inspect** again to confirm all required outputs (`output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are present.  
11. **Submit via `finish_work_order`** only after all outputs are confirmed and no work units remain unused.  

## Cautions  
- **Strict Dependency Ordering**: Repeating a completed operation (e.g., `form_core`) or skipping a step (e.g., omitting `calibrate_bench`) will scrap the workpiece.  
- **Resource Conservation**: With only 24 work units available, each step must be executed exactly once. Avoid redundant inspections or unnecessary actions.  
- **Submission Timing**: `finish_work_order` must be used, not `deliver`, as per the task instruction. Submission must occur only after all six processing steps are completed and all required outputs are confirmed via inspection.  
- **Starting Stock Assumptions**: The initial state assumes no pre-processed outputs are present. If future tasks involve starting_stock with pre-processed outputs, adjust the workflow accordingly.  

Current observations and environment feedback always override this skill.