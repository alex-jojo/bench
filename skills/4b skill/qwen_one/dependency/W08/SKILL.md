

**Skill:**  
**Process Work Orders by Inspecting, Sequentially Executing Required Steps, and Submitting When Complete**  

**Rules:**  
1. **Inspect First:** Begin each work order by calling `inspect` to check available outputs and required prerequisites.  
2. **Respect Dependencies:** Process steps in the correct order, ensuring all inputs for a tool are available before executing it.  
3. **Reuse Available Outputs:** Skip processing steps if their outputs are already present in the starting stock or previously completed.  
4. **Submit When Ready:** Use `finish_work_order` or `deliver` only when all required outputs are achieved and the work order meets acceptance criteria.  

**Applicability:**  
- **Success Cases (R01–R07, R09–R10):**  
  - Directly called the required tool (e.g., `treat_core`, `form_core`) after inspecting, then submitted.  
  - Avoided reprocessing existing outputs (e.g., R04 used pre-existing `activate_joint`).  
- **Failure Cases (R11–R14):**  
  - Failed due to missing prerequisites (e.g., R11 tried `form_core` without prior `shape_joint`).  
  - Reprocessed existing outputs (e.g., R20 tried `treat_core` when already present).  

**Unresolved Cases:**  
- **Ambiguity in Dependencies:** Some trajectories (e.g., R18) required multiple steps but failed during submission due to incomplete validation.  
- **Product Acceptance Rules:** Cases like R18 highlight that submission may fail if the final product does not meet acceptance criteria, even if all outputs are present.  

**Key Observations:**  
- **Efficiency:** Successful workflows minimized calls by leveraging starting stock and reusing outputs.  
- **Order Matters:** Processing steps out of order (e.g., R12) or reprocessing existing outputs (R20) leads to failure.  
- **Inspection as Critical:** `inspect` is essential to infer missing steps and avoid errors.  

**Actionable Strategy:**  
Always start with `inspect`, process required steps in dependency order, and submit only when all outputs are confirmed. Avoid redundant processing and ensure all prerequisites are met.