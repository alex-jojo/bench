---
name: dependency-w10-r04
description: |
  Provisional Skill: Direct Shaping of Joint When Activated Joint is Available
---

### Provisional Skill: Direct Shaping of Joint When Activated Joint is Available  
**Purpose**  
Shape a joint directly using the shape_joint tool when the activated joint (output:activate_joint) is pre-existing in starting_stock, bypassing intermediate steps.  

**When to Use**  
- When the target output is `output:shape_joint`  
- When `output:activate_joint` is confirmed in `starting_stock` via inspection  
- For local orders requiring only the shaped joint output  

**Inputs / Expected Context**  
- `starting_stock` containing `output:activate_joint`  
- A work order targeting `output:shape_joint`  

**Workflow**  
1. [reuse skill: direct-tool-application | when: activate_joint is in starting_stock | provides: shape_joint]  
2. Confirm `output:shape_joint` appears in `available_outputs` via inspection.  
3. Submit via `finish_work_order` for local targets.  

**Verification**  
- Ensure `output:shape_joint` is in `available_outputs` after execution.  
- Confirm no intermediate steps (e.g., calibration, core formation) are required.  

**Constraints / Guardrails**  
- Requires explicit presence of `output:activate_joint` in `starting_stock`.  
- Single-use: Repeating the tool after success scrapes the workpiece.  
- Only applicable when `output:shape_joint` is the sole target output.  

**Output**  
`output:shape_joint` ready for submission via `finish_work_order`.
