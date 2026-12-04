# Product-Orion Core Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-assembly of a qualified product-orion product by sequentially executing core formation, treatment, unit assembly, tuning, and packaging steps.  

## Possible Strategies  
1. **Core Formation and Treatment**: Begin with `form_core` and `treat_core` to prepare the foundational component.  
2. **Structural Assembly**: Use `shape_joint` and `calibrate_bench` to ensure structural integrity.  
3. **Unit Assembly and Tuning**: Execute `assemble_unit`, `tune_unit`, and `package_unit` to finalize the product.  
4. **Verification**: Confirm all required outputs are present via `inspect`.  
5. **Submission**: Submit via `finish_work_order` only when all acceptance criteria are met.  

## Retrieved Lessons  
- **Core-Assembly Sequence for Product-orion (dependency-w12-r05)**: Confirms that `form_core` → `assemble_unit` → `activate_joint` → `shape_joint` → `calibrate_bench` → `tune_unit` is a valid path, though later skills indicate additional steps may be required.  
- **Product-orion Assembly Workflow (dependency-w12-r19)**: Highlights that missing `assemble_unit` or `package_unit` results in rejection, emphasizing their necessity.  
- **Product Delivery Sequence (dependency-w12-r10)**: Validates that `package_unit` and `assemble_unit` are mandatory for delivery acceptance.  

## Execution Checklist  
1. **Form Core**: Execute `form_core` to generate `output:form_core`.  
2. **Treat Core**: Execute `treat_core` to generate `output:treat_core`.  
3. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint`.  
4. **Calibrate Bench**: Execute `calibrate_bench` to generate `output:calibrate_bench`.  
5. **Assemble Unit**: Execute `assemble_unit` to generate `output:assemble_unit`.  
6. **Tune Unit**: Execute `tune_unit` to generate `output:tune_unit`.  
7. **Package Unit**: Execute `package_unit` to generate `output:package_unit`.  
8. **Inspect**: Use `inspect` to verify all required outputs (`form_core`, `treat_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are present.  
9. **Submit**: Use `finish_work_order` to submit the product only if all outputs are confirmed.  

## Cautions  
- **Single-Use Processing**: Repeating any operation (e.g., re-running `form_core`) will permanently scrap the workpiece.  
- **Strict Prerequisites**: Steps like `assemble_unit` and `package_unit` are mandatory; skipping them results in rejection.  
- **Resource Constraints**: With 24 work units and 32 calls, optimize step order to avoid exceeding limits.  
- **Verification Mandatory**: Always use `inspect` before submission to confirm all outputs are generated.  

Current observations and environment feedback always override this skill.