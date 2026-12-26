

### Reusable Skill: Sequential Processing with Prerequisite Checks

**Supported Rules:**  
1. **Inspection First:** Begin with an `inspect` to identify available outputs and starting stock.  
2. **Prerequisite-Driven Processing:** Perform steps only if their prerequisites are met (e.g., `form_core` requires `treat_core`).  
3. **Ordered Execution:** Follow a sequence of steps that build toward the target output (e.g., `treat_core` → `form_core` → `assemble_unit` → `submit`).  
4. **Submission:** Use `finish_work_order` for product targets or `deliver` for delivery orders once all required outputs are achieved.  

**Applicability:**  
- **Direct Output:** If the required output (e.g., `output:form_core`) is already in starting stock, submit directly.  
- **Multi-Step Chains:** For complex targets (e.g., `product-nova`), execute steps in dependency order (e.g., `treat_core` → `form_core` → `activate_joint` → `assemble_unit`).  
- **Error Handling:** Skip invalid steps (e.g., `form_core` without `treat_core`) to avoid irreversible failures.  

**Unresolved Cases:**  
- **Ambiguity in Dependencies:** Some steps (e.g., `assemble_unit`) may depend on non-obvious prerequisites (e.g., `calibrate_bench`).  
- **Optional Steps:** Trajectories like R08 include `package_unit` before submission, which may vary by instance rules.  

**Example Workflow:**  
1. `inspect` → Confirm available outputs.  
2. If `treat_core` is missing, run `treat_core`.  
3. Run `form_core` (requires `treat_core`).  
4. Run `activate_joint` (requires `form_core`).  
5. Run `assemble_unit` (requires `activate_joint` and `form_core`).  
6. Submit via `finish_work_order` or `deliver` based on the target.  

This skill ensures minimal calls by prioritizing prerequisites and avoiding redundant steps.