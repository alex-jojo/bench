

# Reusable Skill: Processing Dependencies and Product Acceptance

## Supported Rules
1. **Direct Output Production**: For local orders (e.g., "produce output:treat_core"), directly execute the required processing tool if the output is not already in starting_stock.  
   - *Example*: R01 used `treat_core` directly to fulfill "treated core output" target.

2. **Product Acceptance Requirements**: For product targets (e.g., "product-luma", "product-nova"), all required component outputs must be present in `available_outputs` before submission.  
   - *Example*: R05 required `form_core`, `activate_joint`, `shape_joint`, and `assemble_unit` to produce "product-luma".

3. **Prerequisite Validation**: Use `inspect` to confirm available outputs and prerequisites before executing a tool. Failing to do so may trigger "missing_processing_prerequisite" errors.  
   - *Example*: R11 failed because `form_core` was executed without verifying if `calibrate_bench` was completed.

4. **Submission Tool Selection**: Use `finish_work_order` for local/product targets and `deliver` for delivery targets. Incorrect tool use results in rejection.  
   - *Example*: R19 failed because `finish_work_order` was used for "product-nova" without meeting all acceptance rules.

## Applicability
- **Local Orders**: Directly produce the required output (e.g., R01–R06).  
- **Product Orders**: Sequence component production (e.g., `form_core` → `activate_joint` → `assemble_unit` → `finish_work_order`, as in R05).  
- **Delivery Orders**: Include packaging and delivery steps (e.g., R08: `package_unit` → `deliver`).

## Unresolved Cases
- **Implicit Dependencies**: Some tools (e.g., `assemble_unit`) may require unlisted prerequisites (e.g., `calibrate_bench` in R14).  
- **Order Flexibility**: While R05 and R07 used similar sequences, variations in step order (e.g., `tune_unit` before `assemble_unit`) may still succeed if dependencies are met.  
- **Product-Specific Rules**: Acceptance rules for "product-luma" vs. "product-nova" are not explicitly defined in the data.

## Counterexamples
- **Failure Due to Missing Prerequisites**:  
  - *R11*: `form_core` executed without `calibrate_bench` → "missing_processing_prerequisite".  
  - *R13*: `assemble_unit` executed without `treat_core` → "missing_processing_prerequisite".  
- **Submission Rejection**:  
  - *R18*: `finish_work_order` used for "product-luma" without `calibrate_bench` → "publication_rejected".  
  - *R20*: `deliver` used without `package_unit` → "publication_rejected".  

## Key Observations
- All successful submissions (e.g., R05, R07, R08) completed all required outputs before submission.  
- Failed cases (e.g., R11–R14, R18–R20) either skipped prerequisites or used incorrect submission tools.  
- `inspect` is critical for diagnosing missing prerequisites (e.g., R12 used `inspect` before failing).  

**Action Plan**: For new tasks, first use `inspect` to verify prerequisites, sequence required outputs in a valid order, and ensure submission aligns with the target type (local, product, or delivery).