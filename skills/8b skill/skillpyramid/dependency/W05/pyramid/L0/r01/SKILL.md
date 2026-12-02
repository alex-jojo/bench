---
name: dependency-w05-r01
description: |
  Provisional Skill: Direct Treated Core Production
---

### Provisional Skill: Direct Treated Core Production  
**Supported Rule**: If the target is `output:treat_core` and no prior processing has been performed (starting_stock is unprocessed), then the `treat_core` tool can be applied directly to produce the required output.  

**Observations**:  
- The trajectory shows `treat_core` was executed without prerequisites (no prior steps like `form_core` or `calibrate_bench`).  
- Inspection confirmed `output:treat_core` was available immediately after `treat_core` processing.  
- Submission via `finish_work_order` succeeded, validating the output met the target.  

**Untested Possibility**:  
- The `treat_core` tool might require implicit inputs (e.g., a pre-formed core) not explicitly listed in starting_stock. However, the evidence here shows it works without them.  

**Rule Applicability**:  
- Valid for work orders with the same target and starting_stock conditions.  
- Does not apply to orders requiring additional steps (e.g., `form_core` before `treat_core`).  

**Unresolved Cases**:  
- If starting_stock includes unlisted inputs (e.g., a formed core), `treat_core` might still require prior steps. This scenario is not ruled out by the current evidence.
