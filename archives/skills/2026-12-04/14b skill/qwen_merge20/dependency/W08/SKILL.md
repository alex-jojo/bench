

# **Synthesized Skill: Sequential Processing for Product Assembly and Delivery**

---

## **Application Procedure**

1. **Inspect Initial State**  
   - Use `inspect` to verify `available_outputs` and `starting_stock`.  
   - Confirm the target output (e.g., `output:assemble_unit`, `output:package_unit`, `product-nova`) and the acceptance rule (local vs. product/delivery order).  

2. **Determine Required Steps**  
   - If the target output is **already present** in `starting_stock`, skip processing and submit via `finish_work_order` (no further steps required).  
   - If the target requires **additional processing**, follow the dependency chain below.  

3. **Execute Processing Steps in Order**  
   - **Core Processing**:  
     - If `output:form_core` is required:  
       - Ensure `calibrate_bench` is completed first (see R11).  
       - Execute `form_core` → `treat_core` (if needed).  
     - If `output:shape_joint` is required:  
       - Ensure `activate_joint` is completed first (see R12).  
       - Execute `shape_joint`.  

   - **Assembly and Calibration**:  
     - Execute `assemble_unit` **only after** `shape_joint` is completed (R14).  
     - Execute `calibrate_bench` **before** `form_core` (R11) or `tune_unit` (R16).  

   - **Tuning and Packaging**:  
     - Execute `tune_unit` **only after** `calibrate_bench` (R16).  
     - Execute `package_unit` **only after** `tune_unit` (R17).  

   - **Final Submission**:  
     - For **product/delivery orders**, ensure all acceptance rule outputs (e.g., `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are completed.  
     - Use `deliver` for delivery targets; use `finish_work_order` for local targets.  

4. **Avoid Redundancy and Scrapping**  
   - Never repeat a completed operation (e.g., re-running `form_core` after it has produced output).  
   - If a step fails due to `missing_processing_prerequisite`, inspect and resolve the missing input before retrying.  

---

## **Conditional Rules**

| **Condition** | **Action** |
|--------------|------------|
| Target is `output:treat_core` and `starting_stock` includes it | Skip processing; submit via `finish_work_order` (R01). |
| Target is `output:form_core` and `starting_stock` lacks it | Execute `form_core` **after** `calibrate_bench` (R11). |
| Target is `output:assemble_unit` | Ensure `shape_joint` is completed first (R14). |
| Target is `output:package_unit` | Ensure `tune_unit` is completed first (R17). |
| Target is `product-nova` | Require all of: `assemble_unit`, `calibrate_bench`, `form_core`, `shape_joint`, and `tune_unit` (R18). |
| Starting stock includes `output:activate_joint` and `output:treat_core` | Proceed to `shape_joint` (R12) if `output:form_core` is needed. |
| Processing fails with `missing_processing_prerequisite` | Inspect and resolve the missing input (e.g., complete `calibrate_bench` for `form_core` or `tune_unit` for `package_unit`). |

---

## **Unresolved Cases**

1. **Dependency Ambiguities**:  
   - Whether `calibrate_bench` is universally required for `form_core` (R11) or if it can be skipped in some configurations.  
   - Whether `treat_core` is a prerequisite for `assemble_unit` (R13) or if it can be omitted in certain contexts.  

2. **Order Flexibility**:  
   - Whether `calibrate_bench` and `tune_unit` can be reordered (R07, R10).  
   - Whether `package_unit` is strictly required for `product-nova` (R18) or if it can be omitted.  

3. **Starting Stock Validity**:  
   - Whether pre-existing `output:treat_core` in `starting_stock` meets acceptance rules (R20) or if it might be invalid.  

4. **Tool-Specific Prerequisites**:  
   - Whether `calibrate_bench` has untested prerequisites beyond `form_core` (R15).  
   - Whether `assemble_unit` requires `output:form_core` (R13) or if it can proceed without it.  

---

## **Preserved Alternatives**

- **Reordering Independent Steps**:  
  - `calibrate_bench` and `tune_unit` may be reordered if dependencies are met (R07, R10).  
  - `shape_joint` and `form_core` may be reordered if `calibrate_bench` is already completed (R11).  

- **Alternative Paths for Product-Nova**:  
  - `package_unit` might not be required for `product-nova` (R18), though it was absent in the observed failure.  
  - `inspect` steps might validate intermediate outputs (R19) instead of requiring `package_unit`.  

---

## **Constraints and Notes**

- **Single-Use Processing**: Repeating a completed operation (e.g., re-running `form_core`) permanently scraps the workpiece (public rules).  
- **Efficiency**: Use the fewest calls and work units by reusing existing outputs (e.g., skip `form_core` if `output:form_core` is in `starting_stock`).  
- **Submission Tools**:  
  - Use `deliver` for product/delivery orders.  
  - Use `finish_work_order` for local orders targeting a named output.  

--- 

This skill balances observed dependencies with unresolved ambiguities, ensuring compliance with the public task rules while allowing flexibility for untested scenarios.