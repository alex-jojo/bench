---
name: dependency-w06-r05
description: |
  Produce assemble_unit output by reusing direct-tool-execution for prerequisite steps
---

### Skill: Assembly-Station Output Production with Direct Tool Execution  
**Purpose**  
Generate `output:assemble_unit` by reusing direct-tool-execution for prerequisite steps and final assembly.

**When to Use**  
- When `output:assemble_unit` is required and starting_stock contains all prerequisites for `treat_core`, `form_core`, and `shape_joint`.  
- When `output:activate_joint` is pre-existing in starting_stock.  

**Inputs / Expected Context**  
- Starting_stock must include:  
  - All prerequisites for `treat_core`, `form_core`, and `shape_joint`.  
  - `output:activate_joint` (pre-existing).  

**Workflow**  
1. **[reuse skill: direct-tool-execution | when: treat_core prerequisites are met | provides: output:treat_core]**  
2. **[reuse skill: direct-tool-execution | when: form_core prerequisites are met | provides: output:form_core]**  
3. **[reuse skill: direct-tool-execution | when: shape_joint prerequisites are met | provides: output:shape_joint]**  
4. **Assemble the unit** (`assemble_unit`) → generates `output:assemble_unit`.  

**Verification**  
- Confirm `available_outputs` includes `output:assemble_unit`.  
- Validate all prerequisite outputs were successfully generated via reuse.  

**Constraints / Guardrails**  
- Requires `output:activate_joint` to be present in starting_stock.  
- Single-use: Repeating steps after success scraps the workpiece.  
- Cannot be applied if prerequisites are missing in starting_stock.  

**Output**  
- `output:assemble_unit` assembled from prerequisite outputs and pre-existing `output:activate_joint`.
