---
name: dependency-w10-r03
description: |
  Provisional Skill: Direct Activation for Joint Output using Reusable Tool Application
---

### Provisional Skill: Direct Activation for Joint Output  
**Purpose**  
Execute a direct tool application for joint activation when inputs are available in starting_stock, leveraging a reusable atomic capability.

**When to Use**  
- For local orders requiring `output:activate_joint`  
- When `treat_core`, `activate_joint`, or `shape_joint` inputs are confirmed in `starting_stock`  
- As a specialized case of direct tool application for joint workflows  

**Inputs / Expected Context**  
- `starting_stock` containing the required input for `activate_joint` (e.g., raw joint material)  
- A work order targeting `output:activate_joint` as the sole deliverable  

**Workflow**  
1. [reuse skill: direct-tool-application | when: input confirmed in starting_stock | provides: direct tool execution]  
2. Use `finish_work_order` to submit the completed `output:activate_joint` target  

**Verification**  
- Confirm `output:activate_joint` appears in `available_outputs` after tool execution  
- Ensure no intermediate steps (e.g., calibration, core formation) are required for this target  

**Constraints / Guardrails**  
- Only applicable to `activate_joint` workflows; other tools require separate handling  
- Input must be explicitly present in `starting_stock` for direct application  
- Single-use: Repeating the tool after success scrapes the workpiece  

**Output**  
`output:activate_joint` ready for submission via `finish_work_order` for local targets
