

**Skill: Efficient Work Order Processing with Prerequisite Checks**  
**Rules:**  
1. **Inspect First:** Begin with an `inspect` action to identify available outputs and required processing steps.  
2. **Process Required Steps in Order:** Execute processing tools (e.g., `treat_core`, `form_core`, `assemble_unit`) in the sequence dictated by the target output, ensuring all prerequisites are met.  
3. **Confirm Completion via Inspection:** After processing, re-inspect to verify the output is available.  
4. **Submit When Ready:** Use `finish_work_order` for local targets or `deliver` for product delivery once all required outputs are achieved.  

**Applicability:**  
- Applies to work orders requiring single or multiple outputs (e.g., `treat_core`, `assemble_unit`, `deliver`).  
- Resolves dependencies by processing steps in order, avoiding reprocessing or missing prerequisites.  

**Unresolved Cases:**  
- **Multiple Prerequisite Paths:** If multiple processing sequences could achieve the target, prioritize the one aligning with observed success patterns (e.g., `form_core` → `assemble_unit`).  
- **Preexisting Outputs:** If starting stock includes required outputs (e.g., `treat_core`), skip redundant processing steps.  

**Example:**  
For a target requiring `assemble_unit`, process `form_core` and `treat_core` first, then `assemble_unit`, confirming each step via inspection before submission.  

**Note:** Skipping inspection or processing steps without confirming prerequisites leads to failures (e.g., `R11` failed due to missing `form_core`).