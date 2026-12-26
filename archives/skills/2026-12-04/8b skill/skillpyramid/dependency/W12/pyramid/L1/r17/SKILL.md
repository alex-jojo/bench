---
name: dependency-w12-r17
description: |
  Provisional Skill: Packaging-Station Output Dependency with Direct Execution
---

### Provisional Skill: Packaging-Station Output Dependency with Direct Execution  
**Purpose**  
Produce `output:package_unit` by completing prerequisite steps via direct tool execution, then submitting the final output.  

**When to Use**  
- When the workpiece has completed `assemble_unit` and `calibrate_bench` through direct execution.  
- When starting stock includes `form_core` and `treat_core` (as in this instance).  

**Inputs / Expected Context**  
- Starting stock must include `form_core` and `treat_core`.  
- Prerequisite steps `assemble_unit` and `calibrate_bench` must be completed via direct execution.  

**Workflow**  
1. **[reuse skill: direct-tool-execution | when: assemble_unit | provides: assemble-station output]**  
2. **[reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrated fixture output]**  
3. **[reuse skill: direct-tool-execution | when: package_unit | provides: packaging-station output]**  
4. **Inspect** to confirm all required outputs are available.  
5. **Submit** using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm `assemble_unit`, `calibrate_bench`, and `package_unit` outputs are present via `inspect`.  

**Constraints / Guardrails**  
- Prerequisites `assemble_unit` and `calibrate_bench` must be completed via direct execution.  
- Cannot be used if prerequisites are missing or incomplete.  
- Starting stock must satisfy all tool-specific input requirements for `package_unit`.  

**Output**  
- `output:package_unit` produced through direct execution of prerequisites and final tool.
