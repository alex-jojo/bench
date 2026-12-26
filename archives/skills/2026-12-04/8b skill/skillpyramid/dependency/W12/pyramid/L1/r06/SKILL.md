---
name: dependency-w12-r06
description: |
  Produce calibrated fixture by directly executing calibrate_bench tool
---

### Calibrated Fixture Production via Direct Execution  
**Purpose**  
Generate the calibrated fixture output by directly executing the `calibrate_bench` tool without requiring intermediate steps.  

**When to Use**  
- When the target output is `output:calibrate_bench` and no prerequisites are needed.  
- When the work order’s acceptance rule explicitly requires direct tool execution for calibration.  

**Inputs / Expected Context**  
- Starting stock must include the `calibrate_bench` tool.  
- No intermediate steps (e.g., joint activation/shaping) are required for this task.  

**Workflow**  
1. **Inspect** the workpiece to confirm `calibrate_bench` is available in starting stock.  
2. [reuse skill: direct-tool-execution | when: calibrate_bench | provides: direct tool execution]  
3. **Inspect again** to verify `output:calibrate_bench` is available.  
4. **Submit** using `finish_work_order` to complete the local target.  

**Verification**  
- Confirm `output:calibrate_bench` is present via `inspect`.  
- Ensure no intermediate steps were executed, as they are not required for this task.  

**Constraints / Guardrails**  
- Only applicable for work orders explicitly targeting `output:calibrate_bench`.  
- Cannot be used if the tool requires hidden prerequisites (e.g., joint activation).  
- Starting stock must include `calibrate_bench` without dependencies.  

**Output**  
- `output:calibrate_bench` as the calibrated fixture result.
