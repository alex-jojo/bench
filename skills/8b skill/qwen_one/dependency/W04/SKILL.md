

### Reusable Skill: Core-Driven Processing Chain with Prerequisite Checks

**Supported Rules:**  
1. **Inspection First:** Begin with `inspect` to identify starting stock and available outputs.  
2. **Prerequisite-Driven Execution:** Execute processing steps only if their inputs are present. For example:  
   - `treat_core` must precede `form_core`.  
   - `activate_joint` requires `treat_core` or `form_core` (observed in R03, R05).  
   - `shape_joint` depends on `activate_joint` (R04, R05).  
3. **Sequential Assembly:** For product delivery, follow:  
   `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  
4. **Direct Submission:** Use `finish_work_order` for single-output targets (e.g., `treat_core`, `form_core`). Use `deliver` for product delivery (R08, R10).  
5. **Error Avoidance:** Skip steps without prerequisites (e.g., R11 failed due to missing `form_core` input).  

**Unresolved Cases:**  
- **Ambiguity in Independent Steps:** Some steps (e.g., `calibrate_bench`) may be optional or reorderable, but their absence doesn’t invalidate the chain.  
- **Product-Specific Rules:** Variations in acceptance criteria (e.g., `product-solis` vs. `product-luma`) may require additional steps not observed in training data.  

**Applicability:**  
This skill works for tasks requiring core-based workflows, ensuring minimal calls by prioritizing prerequisites and avoiding redundant operations. It adapts to starting stock (e.g., pre-existing `treat_core` in R02) and submission tools.  

**Example Workflow:**  
1. `inspect` → 2. `treat_core` (if not present) → 3. `form_core` → 4. `activate_joint` → 5. `shape_joint` → 6. `assemble_unit` → 7. `tune_unit` → 8. `package_unit` → 9. `deliver` (or `finish_work_order`).  

This skill balances efficiency with correctness by enforcing dependencies and leveraging existing stock.