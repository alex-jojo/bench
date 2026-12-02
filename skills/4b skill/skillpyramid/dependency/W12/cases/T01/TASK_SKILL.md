# Product-orion Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A sequential product-assembly task to generate a qualified *product-orion* by executing core-forming → core-treatment → joint-shaping → joint-activation → assembly → tuning → packaging in order, ensuring all required outputs are met before submission.

## Possible Strategies
Follow the product-delivery-process framework to execute core-forming → core-treatment → joint-shaping → joint-activation → assembly → tuning → packaging in order. Verify each step's prerequisites before proceeding, and use `inspect` to confirm outputs. Submit via `finish_work_order` after all steps are completed.

## Retrieved Lessons
- **product-delivery-process**: Enforce sequential execution of core-forming, core-treatment, joint-shaping, joint-activation, assembly, tuning, and packaging.
- **sequential-processing-workflow**: Ensure steps are applied in the specified order to avoid irreversible failures.
- **dependency-w12-r09**: Confirm single-product target requires all outputs: `form_core`, `assemble_unit`, `package_unit`, and intermediate steps.
- **dependency-w12-r07**: Use minimal calls (5 total) by prioritizing required steps and skipping optional ones.

## Execution Checklist
1. **Execute form_core** (requires no inputs, produces `output:form_core`).  
2. **Execute treat_core** (requires `form_core`, produces `output:treat_core`).  
3. **Execute shape_joint** (requires `treat_core`, produces `output:shape_joint`).  
4. **Execute activate_joint** (requires `shape_joint`, produces `output:activate_joint`).  
5. **Execute assemble_unit** (requires `form_core` and `activate_joint`, produces `output:assemble_unit`).  
6. **Execute tune_unit** (requires `assemble_unit`, produces `output:tune_unit`).  
7. **Execute package_unit** (requires `tune_unit`, produces `output:package_unit`).  
8. **Inspect** to verify all outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are present.  
9. **Submit via finish_work_order** to complete the work order.

## Cautions
- Do not repeat completed operations (e.g., re-run `form_core` after it’s already been executed).  
- Verify all inputs are available before proceeding to the next step.  
- Monitor `work_units` (start with 24) and `remaining_calls` (start with 32).  
- The order of steps is critical; missing any step will permanently end the work order.  
- `inspect` must be used after all steps to confirm outputs before submission.  
- Use `finish_work_order` only after all required outputs are present in `available_outputs`.  
- The starting stock has no pre-supplied outputs, so all steps must be explicitly executed.