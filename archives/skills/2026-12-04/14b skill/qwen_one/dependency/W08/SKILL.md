

### Reusable Skill: Direct Output Production and Submission

**Rule:**  
To produce a specific output (e.g., `output:treat_core`, `output:form_core`), if it is not already present in the starting stock, perform the corresponding processing step (e.g., `treat_core`, `form_core`). After successful processing, inspect to confirm availability, then submit using `finish_work_order`. For product delivery targets (e.g., `delivered`), ensure all required intermediate outputs (e.g., `form_core`, `assemble_unit`, `package_unit`) are produced in sequence, then submit using `deliver`.

**Applicability:**  
- **Local Output Targets:** Directly process the required output if missing, then submit.  
  *Example:* If the target is `output:treat_core` and it is not in starting stock, run `treat_core`, inspect, and submit.  
- **Product/Delivery Targets:** Follow a chain of required processing steps (e.g., `form_core` → `assemble_unit` → `calibrate_bench` → `package_unit`) to generate all required components, then deliver.  

**Unresolved Cases:**  
- **Prerequisite Dependencies:** If a processing step requires multiple prerequisites (e.g., `assemble_unit` needs `form_core` and `shape_joint`), the order must be inferred from the starting stock.  
- **Product Acceptance Rules:** The exact sequence of steps for product delivery (e.g., `tune_unit` vs. `package_unit`) may vary depending on unobserved rules.  

**Counterexample Check:**  
- **Failure in R11:** Attempting `form_core` without `treat_core` in starting stock caused a failure, confirming the need to verify prerequisites.  
- **Success in R05:** Multiple steps (`treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit`) were required for a product target, demonstrating the need for sequential processing.  

**Preserved Alternatives:**  
- If multiple paths exist to produce a required output (e.g., `output:shape_joint` via `activate_joint` or `treat_core`), the choice of path may depend on starting stock or efficiency.  

**Conclusion:**  
This skill prioritizes direct production of required outputs, with submission after confirmation. For complex targets, sequential processing of dependent steps is necessary. Always inspect after processing to validate outputs before submission.