# Product-Nova Manufacturing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level abstraction of the sequential processing steps required to manufacture a qualified product-nova, ensuring all dependent operations are completed in order to meet delivery acceptance criteria.

## Possible Strategies
Follow the canonical workflow for product manufacturing, leveraging pre-existing outputs (activated joint and treated core) and performing required steps in sequence. The process includes core formation, assembly, calibration, tuning, packaging, and final delivery.

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Sequential workflow structure for core treatment, formation, joint shaping, assembly, calibration, tuning, packaging, and delivery.
- **dependency-w08-r09**: Leveraging pre-existing outputs (activated joint and treated core) to reduce redundant processing.
- **dependency-w08-r07**: Targeted product qualification requires assembled unit, calibrated bench, shaped joint, and tuned unit, along with pre-supplied starting stock.

## Execution Checklist
1. **Form Core**: Execute `form_core` to generate the required `output:form_core` using the pre-supplied `output:treat_core` as input.  
2. **Assemble Unit**: Run `assemble_unit` after `form_core` is completed, using the treated core and activated joint.  
3. **Calibrate Bench**: Perform `calibrate_bench` following assembly to ensure fixture readiness.  
4. **Tune Unit**: Execute `tune_unit` after calibration to finalize unit adjustments.  
5. **Package Unit**: Run `package_unit` to prepare the product for delivery.  
6. **Submit for Delivery**: Use `finish_work_order` to submit the packaged unit for acceptance once all required outputs are present.

## Cautions
- Ensure all prerequisites are met before proceeding to the next step (e.g., `form_core` must be completed before `assemble_unit`).  
- Verify that all required outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are generated before submission.  
- Do not skip steps that are explicitly required by the acceptance rules (e.g., `assemble_unit` and `tune_unit`).  
- If `calibrate_bench` is omitted, it may invalidate the product qualification, though this is untested in the current context.  

Current observations and environment feedback always override this skill.