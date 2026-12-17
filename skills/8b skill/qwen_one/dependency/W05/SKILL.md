

### Reusable Skill: Core-Driven Assembly Workflow

**Supported Rules:**
1. **Direct Output Production:**  
   - If the required output is already present in the starting stock (e.g., `output:treat_core` in R02), directly proceed to the final submission.  
   - Example: `treat_core` → `finish_work_order` (R01), `form_core` → `finish_work_order` (R02).

2. **Sequential Processing with Dependencies:**  
   - For outputs requiring prior steps (e.g., `form_core` depends on `treat_core`), follow the chain:  
     `inspect` → `treat_core` → `form_core` → `assemble_unit` → `package_unit` → `deliver` (R08).  
   - If intermediate outputs are missing (e.g., `shape_joint` without `activate_joint`), fail (R11, R12).  

3. **Prerequisite Validation:**  
   - Always use `inspect` to verify available outputs and completed operations before initiating a new step.  
   - Avoid missing prerequisites (e.g., `tune_unit` without `calibrate_bench` or `assemble_unit` in R16, R17).  

4. **Optimized Call Efficiency:**  
   - Minimize calls by reusing outputs (e.g., `assemble_unit` uses `activate_joint` and `form_core` from starting stock in R05).  
   - Submit only after all required outputs are achieved (e.g., `package_unit` → `deliver` in R08).  

**Unresolved Cases:**  
- **Ambiguous Dependencies:**  
  - Some workflows (e.g., R05) require multiple steps (`treat_core` → `form_core` → `shape_joint` → `assemble_unit`) without explicit rules.  
  - **Resolution:** Assume sequential dependencies unless stated otherwise.  

- **Product Delivery Variability:**  
  - R08 and R09 require packaging (`package_unit`) before delivery, while R06 skips packaging.  
  - **Resolution:** Follow the target’s acceptance rule (e.g., `deliver` requires `package_unit` in R08).  

**Applicability:**  
This skill applies to work orders requiring core-based assembly (e.g., `form_core`, `treat_core`, `assemble_unit`) with clear input-output dependencies. It avoids redundant steps and ensures prerequisites are met via `inspect`.  

**Example Workflow:**  
1. `inspect` → 2. `treat_core` (if missing) → 3. `form_core` → 4. `shape_joint` → 5. `assemble_unit` → 6. `package_unit` → 7. `deliver`.  

**Counterexamples:**  
- Missing steps (R11, R12) or incorrect order (R16) result in failures.  
- Direct submission without prerequisites (R19) leads to rejection.  

This skill balances efficiency with dependency checks, ensuring optimal completion while avoiding irreversible errors.