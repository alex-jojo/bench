

**Skill: Sequential Processing with Inspection Checks**  
**Rules:**  
1. **Inspect First:** Begin with `inspect` to identify available outputs and required processing steps.  
2. **Process in Order:** Execute processing tools in sequence, ensuring all prerequisites (inputs) are available. For example:  
   - For `output:treat_core`, use `treat_core` directly.  
   - For product targets (e.g., `product-luma`), chain steps like `form_core → activate_joint → shape_joint → assemble_unit`.  
3. **Confirm Outputs:** After each processing step, re-inspect to verify the output is available.  
4. **Submit When Ready:** Use `finish_work_order` or `deliver` once all required outputs are achieved.  

**Applicability:**  
- **Local Orders:** Directly process the required output (e.g., `treat_core`).  
- **Product Orders:** Chain multiple steps (e.g., `form_core`, `activate_joint`, `assemble_unit`) to meet acceptance criteria.  
- **Prerequisite Checks:** If a step lacks required inputs (e.g., `form_core` without `treat_core`), the order fails.  

**Unresolved Cases:**  
- Ambiguity in reordering independent operations (e.g., `calibrate_bench` vs. `form_core`).  
- Cases where partial outputs might be accepted but final submission fails (e.g., `publication_rejected` in R18).  

**Example Workflow:**  
- **R05 (product-nova):**  
  `inspect → form_core → activate_joint → shape_joint → assemble_unit → finish_work_order`.  
- **R01 (treat_core):**  
  `inspect → treat_core → inspect → finish_work_order`.  

**Note:** Always prioritize inspecting before processing to avoid missing prerequisites.