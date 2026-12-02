---
name: dependency-w12-r14
description: |
  Calibrate the bench by reusing the direct-tool-execution skill when treat_core is available in starting stock
---

### Provisional Skill: Calibrate Bench Prerequisites with Direct Execution  
**Purpose**  
Calibrate the bench by reusing the shared direct-tool-execution capability when treat_core is available in starting stock.  

**When to Use**  
- When calibrating the bench (`calibrate_bench`) and the starting stock includes `treat_core`.  
- When intermediate steps (e.g., `form_core`, `assemble_unit`) are unnecessary or already fulfilled.  

**Inputs / Expected Context**  
- Starting stock must include `treat_core` (as per original constraints).  
- No additional intermediate steps required due to direct execution.  

**Workflow**  
1. **Inspect** the workpiece to confirm `treat_core` is present in starting stock.  
2. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: calibrated fixture]  
3. **Inspect again** to verify the `calibrate_bench` output is available.  
4. **Submit** using `finish_work_order` for local targets.  

**Verification**  
- Confirm `calibrate_bench` output is present via `inspect`.  
- Ensure no intermediate steps (e.g., `form_core`, `assemble_unit`) were executed.  

**Constraints / Guardrails**  
- Only applicable if `treat_core` is explicitly present in starting stock.  
- Cannot be used if hidden prerequisites (e.g., `package_unit`, `tune_unit`) are required.  
- Assumes `calibrate_bench` can be executed directly without calibration dependencies.  

**Output**  
- The `calibrate_bench` output (`output:calibrate_bench`).
