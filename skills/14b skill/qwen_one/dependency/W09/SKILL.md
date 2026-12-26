

### Reusable Skill: Processing Dependencies and Product Acceptance

**Rules and Applicability:**

1. **Single-Output Targets (e.g., `output:treat_core`, `output:form_core`):**  
   - Directly execute the corresponding processing tool (e.g., `treat_core`, `form_core`) if no prerequisites are required.  
   - Confirm via `inspect` that the target output is available before submission.  
   - Submit using `finish_work_order`.

2. **Product Targets (e.g., `product-luma`, `product-vela`):**  
   - **Product-luma** requires:  
     - `form_core` (requires `treat_core` in starting stock).  
     - `assemble_unit` (requires `form_core` and `treat_core`).  
   - **Product-vela** requires:  
     - `shape_joint` (requires `activate_joint` in starting stock).  
     - `calibrate_bench` (requires `shape_joint`).  
   - Submit using `finish_work_order` after all required outputs are present.

3. **Delivery Targets (`delivered`):**  
   - Execute the sequence:  
     1. `activate_joint` → 2. `shape_joint` → 3. `calibrate_bench` → 4. `tune_unit` → 5. `package_unit`.  
   - Submit using `deliver` after all steps complete.  

**Unresolved Cases:**  
- **Prerequisite Conflicts:** Some steps (e.g., `form_core`, `shape_joint`) require specific inputs (e.g., `treat_core`, `activate_joint`) that must be present in starting stock or generated earlier. Missing prerequisites result in `missing_processing_prerequisite` errors (e.g., R11, R12).  
- **Order Sensitivity:** Steps like `tune_unit` (R07) depend on prior completion of `calibrate_bench`, while `package_unit` (R08) requires `tune_unit` and `assemble_unit`. Incorrect ordering causes failures (e.g., R15, R18).  

**Key Observations:**  
- Use `inspect` to validate available outputs and prerequisites before executing steps.  
- Submission tools (`finish_work_order`, `deliver`) are determined by the target type.  
- Product-specific rules (e.g., `product-luma` vs. `product-vela`) require distinct processing sequences.  

**Counterexamples:**  
- **Failure (R11):** Attempted `form_core` without `treat_core` in starting stock.  
- **Failure (R18):** Submitted `product-luma` without `assemble_unit`, despite completing `form_core`.  

**Conclusion:**  
Always verify prerequisites and follow target-specific processing sequences. Use `inspect` to confirm readiness before submission.