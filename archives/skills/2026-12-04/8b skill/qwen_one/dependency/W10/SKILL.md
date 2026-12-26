

### Reusable Skill: Sequential Processing with Dependency Checks and Final Submission

**Supported Rules:**  
1. **Initial Inspection:** Begin with `inspect` to identify available outputs and starting stock.  
2. **Prerequisite-Driven Processing:** Execute processing steps only if their prerequisites are met (e.g., `form_core` requires `treat_core` if not already present).  
3. **Ordered Execution:** Perform required operations in a sequence that aligns with product acceptance rules (e.g., `form_core` → `assemble_unit` → `calibrate_bench` → `package_unit` for delivery).  
4. **Final Validation:** After completing all required outputs, use `inspect` to confirm completeness, then submit via `finish_work_order` or `deliver` based on the target.  

**Applicability:**  
- **Local Orders:** Use `finish_work_order` once the target output (e.g., `output:treat_core`) is achieved.  
- **Product Delivery:** Chain steps like `assemble_unit`, `calibrate_bench`, `package_unit`, and `deliver` to meet delivery acceptance rules.  

**Unresolved Cases:**  
- **Parallel Dependencies:** If multiple steps could be reordered (e.g., `tune_unit` vs. `calibrate_bench`), the skill assumes linear execution based on observed trajectories.  
- **Missing Prerequisites:** If a step fails due to missing inputs (e.g., `form_core` without `treat_core`), the skill does not handle retries or alternative paths, as seen in failed trajectories (e.g., R11, R12).  

**Example Workflow:**  
1. `inspect` → 2. Process missing steps (e.g., `treat_core`, `form_core`) → 3. `inspect` → 4. Submit via `finish_work_order` or `deliver`.  

This skill prioritizes dependency validation and sequential execution to minimize errors while adhering to resource constraints.