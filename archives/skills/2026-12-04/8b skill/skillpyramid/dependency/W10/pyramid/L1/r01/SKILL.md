---
name: dependency-w10-r01
description: |
  Provisional Skill: Direct Treated Core Production using Reusable Tool Application
---

### Provisional Skill: Direct Treated Core Production  
**Purpose**  
Produce `output:treat_core` directly when its input is confirmed in starting_stock, leveraging a reusable tool application pattern.

**When to Use**  
- For work orders requiring only `output:treat_core` without intermediate steps  
- When `treat_core` input is verified via inspection in starting_stock  

**Inputs / Expected Context**  
- `starting_stock` containing the input for `treat_core`  
- A work order targeting `output:treat_core` as the sole required output  

**Workflow**  
1. [reuse skill: direct-tool-application | when: treat_core input confirmed | provides: direct tool execution]  
2. Reinspect to verify `output:treat_core` in `available_outputs`  
3. Submit via `finish_work_order` for local targets  

**Verification**  
- Confirm `output:treat_core` appears in `available_outputs` after execution  
- Ensure no missing prerequisites (e.g., `calibrate_bench` for `form_core`) are required  

**Constraints / Guardrails**  
- Input must be explicitly present in `starting_stock`; otherwise, direct application fails  
- Single-use: Repeating the tool after success scrapes the workpiece  
- Only applicable to tools with direct outputs like `treat_core`  

**Output**  
`output:treat_core` ready for submission
