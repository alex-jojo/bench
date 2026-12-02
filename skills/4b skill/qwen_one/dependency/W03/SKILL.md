

**Skill: Sequential Processing and Inspection for Product Assembly**  
**Rules:**  
1. **Inspect First:** Begin each work order with an `inspect` to confirm available outputs and prerequisites.  
2. **Process Required Steps:** Execute processing tools in order, ensuring all inputs are available (reusing existing outputs where possible).  
3. **Verify Outputs:** After processing, re-inspect to confirm the target output(s) are produced.  
4. **Submit When Ready:** Use `finish_work_order` for local/product targets or `deliver` for delivery orders once all acceptance criteria are met.  

**Applicability:**  
- **Local/Products:** Requires specific outputs (e.g., `treat_core`, `form_core`) via direct processing.  
- **Complex Products:** Involves sequential steps (e.g., `treat_core` → `form_core` → `assemble_unit`) to build composite outputs.  
- **Pre-existing Stock:** Reuse starting outputs (e.g., `activated_joint`) to minimize redundant processing.  

**Unresolved Cases:**  
- **Missing Prerequisites:** If a step’s inputs are missing, the order fails (e.g., R11).  
- **Publication Rejection:** Some trajectories fail due to incomplete steps (e.g., R18, R19), requiring additional processing.  

**Example Workflow:**  
- **R01:** `inspect` → `treat_core` → `inspect` → `finish_work_order`.  
- **R05:** `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `finish_work_order`.  
- **R08:** `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `package_unit` → `deliver`.  

**Key Constraints:**  
- **Single-Use Processing:** Repeating operations or missing prerequisites scraps the workpiece.  
- **Efficiency:** Prioritize minimal calls (e.g., R01 uses 4 calls, R05 uses 6).  

**Counterexamples:**  
- **R11/R12:** Failed due to missing prerequisites (e.g., `form_core` without `treat_core`).  
- **R18/R19:** Submission rejected due to incomplete steps (e.g., missing `package_unit`).  

**Resolution Strategy:**  
- Always verify prerequisites via `inspect`.  
- For complex products, ensure all intermediate outputs (e.g., `assemble_unit`) are generated.  
- Use `inspect` to infer missing steps if starting stock is incomplete.