---
name: dependency-w01-r04
description: |
  Provisional Skill: Direct Shaping with Pre-Activated Joint
---

### Provisional Skill: Direct Shaping with Pre-Activated Joint  

**Purpose**  
Produce the shaped joint output by leveraging the direct-single-output-processing skill when the activated joint is available in starting_stock.

**When to Use**  
- Target requires `output:shape_joint` as the deliverable  
- `output:activate_joint` is present in starting_stock  
- No additional processing (e.g., calibration, core-forming) is required  

**Inputs / Expected Context**  
- `output:activate_joint` in starting_stock  
- Explicit target output `output:shape_joint`  
- No prerequisites listed in acceptance rules  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: `output:shape_joint` is target | provides: direct tool execution]  
2. Inspect to confirm `output:shape_joint` is available via `episode_completed_operations`  
3. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `output:shape_joint` appears in `available_outputs`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable for single-output targets  
- Fails if prerequisites are missing or multiple outputs are required  
- Does not handle sequential workflows or dependencies  

**Output**  
- The `output:shape_joint` produced by the shape_joint tool
