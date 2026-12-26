---
name: dependency-w10-r16
description: |
  Provisional Skill: Tuning-Station Output Dependency with Direct Tool Application
---

### Provisional Skill: Tuning-Station Output Dependency with Direct Tool Application  
**Purpose**  
Produce `output:tune_unit` by directly applying the tuning station when its input is available in starting_stock, while handling prerequisite dependencies.

**When to Use**  
- When the target output is `output:tune_unit`  
- When `output:calibrate_bench` is required as a prerequisite  
- When `output:treat_core` and `output:activate_joint` are present in starting_stock  

**Inputs / Expected Context**  
- `starting_stock` containing `output:treat_core`, `output:activate_joint`, and `output:calibrate_bench` (if required)  
- A work order targeting `output:tune_unit`  

**Workflow**  
1. **Inspect** to confirm `output:treat_core` and `output:activate_joint` are in `starting_stock`.  
2. **[reuse skill: direct-tool-application | when: inputs are available | provides: apply tool directly]**  
3. **Reinspect** to verify `output:tune_unit` is in `available_outputs`.  
4. **Submit** via `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm `output:tune_unit` appears in `available_outputs` after execution.  
- Ensure `output:calibrate_bench` is completed prior to `tune_unit` (if required).  

**Constraints / Guardrails**  
- Requires `output:calibrate_bench` as a prerequisite for `tune_unit`.  
- Single-use: Repeating the tool after success scrapes the workpiece.  
- Only applicable when `output:treat_core` and `output:activate_joint` are present in starting_stock.  

**Output**  
`output:tune_unit` ready for submission, with prerequisite `output:calibrate_bench` validated.
