# Sequential Processing for Qualified Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete a product delivery task by reusing existing core and joint outputs, executing missing processing steps in sequence, and submitting the final product.

## Possible Strategies
1. Reuse pre-existing outputs: `treat_core`, `form_core`, `activate_joint`, `assemble_unit`, and `shape_joint` from starting stock.
2. Execute missing steps: `calibrate_bench` → `tune_unit` → `package_unit` to meet delivery acceptance criteria.
3. Verify completion via inspection before final submission.

## Retrieved Lessons
- **Core Formation**: `form_core` and `treat_core` are already present, eliminating the need to reprocess them (from `sequential-processing-for-product-delivery`).
- **Joint Shaping**: `shape_joint` is already present, so no action required (from `dependency-w05-r10`).
- **Assembly**: `assemble_unit` is already present, skipping redundant steps (from `dependency-w05-r08`).
- **Critical Missing Step**: `package_unit` was not executed in prior attempts, which may be required for delivery (from `dependency-w05-r20`).
- **Submission Dependency**: `deliver` requires all outputs in the sequence: `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit` (from `sequential-processing-for-product-delivery`).

## Execution Checklist
- **Confirm Starting Stock**:  
  - `output:treat_core` ✅ (already present)  
  - `output:form_core` ✅ (already present)  
  - `output:activate_joint` ✅ (already present)  
  - `output:assemble_unit` ✅ (already present)  
  - `output:shape_joint` ✅ (already present)  
- **Execute Missing Steps**:  
  1. `calibrate_bench` → produces `output:calibrate_bench` (required for `tune_unit`).  
  2. `tune_unit` → produces `output:tune_unit` (requires `assemble_unit` and `calibrate_bench`).  
  3. `package_unit` → produces `output:package_unit` (requires all prior outputs).  
- **Verify Completion**:  
  - Use `inspect` to confirm `output:calibrate_bench`, `output:tune_unit`, and `output:package_unit` are available.  
- **Submit for Delivery**:  
  - Use `deliver` to finalize the product (requires all outputs in the sequence).

## Cautions
- **Prerequisite Checks**: Ensure `calibrate_bench` and `tune_unit` are completed before `package_unit`.  
- **Avoid Redundancy**: Do not reprocess `form_core`, `shape_joint`, or `assemble_unit` as they are already present.  
- **Resource Limits**: With 24 work units available, prioritize critical steps like `package_unit` to avoid exceeding limits.  
- **Submission Validation**: Confirm `inspect` reports all required outputs before using `deliver` to prevent rejection.  

Current observations and environment feedback always override this skill.