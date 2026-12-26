

### Reusable Skill: Processing Prerequisite Compliance and Ordered Execution

**Rules and Applicability:**

1. **Prerequisite Dependency Check**  
   - *Before performing any processing step (e.g., `form_core`, `assemble_unit`), verify that all required inputs are available in `available_outputs` or were explicitly provided in `starting_stock`.  
   - *Example:* `form_core` requires `treat_core` (observed in R11–R13 failures where `form_core` was attempted without `treat_core`).  
   - *Counterexample:* R11 failed because `form_core` was called without `calibrate_bench` (not explicitly required by `form_core`, but other dependencies may exist).

2. **Ordered Execution for Product Acceptance**  
   - *For product delivery (`deliver`) or product-luma/nova acceptance (`finish_work_order`), execute all required processing steps in a sequence that satisfies acceptance rules.  
   - *Example:* R05 successfully completed `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit` before submitting.  
   - *Counterexample:* R18 failed because `finish_work_order` was called before `tune_unit` and `package_unit`, which are likely required for product-luma acceptance.

3. **Submission Timing**  
   - *Submit only when all required outputs for the target are present in `available_outputs`. Use `inspect` to confirm completeness before submission.  
   - *Example:* R01–R04 submitted immediately after producing the required output (e.g., `treat_core`, `form_core`).  
   - *Counterexample:* R18 and R19 failed because `finish_work_order` was called before all required steps (e.g., `tune_unit`, `package_unit`) were completed.

**Unresolved Alternatives:**  
- The exact acceptance rules for `product-luma`/`product-nova` are not fully specified (e.g., whether `tune_unit` or `package_unit` is mandatory).  
- Some dependencies (e.g., `calibrate_bench` for `assemble_unit`) are inferred from failures but not explicitly stated in tool descriptions.  

**Action Plan:**  
- Use `inspect` to validate prerequisites before each processing step.  
- Follow the sequence of steps observed in successful cases (e.g., `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit`).  
- Submit via `finish_work_order`/`deliver` only after all required outputs are confirmed in `available_outputs`.