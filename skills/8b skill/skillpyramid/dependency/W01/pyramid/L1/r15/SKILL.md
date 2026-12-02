---
name: dependency-w01-r15
description: |
  Execute tuning-station output dependency with direct processing
---

### Tuning-Station Output Dependency with Direct Processing
**Purpose**  
Perform tuning-station processing after ensuring prerequisite assembly via direct single-output processing.

**When to Use**  
- Target requires `tune_unit` with `assemble_unit` as prerequisite  
- `assemble_unit` is not available in starting stock  
- No other dependencies are present  

**Inputs / Expected Context**  
- Explicit target output `output:tune_unit`  
- No pre-existing outputs required for `tune_unit`  
- Dedicated tool `tune_unit` available  
- Starting stock lacks `assemble_unit`  

**Workflow**  
1. [reuse skill: direct-single-output-processing | when: assemble_unit required | provides: assemble_unit]  
2. Execute `tune_unit` to produce `output:tune_unit`  
3. Inspect to confirm `assemble_unit` and `tune_unit` are in `episode_completed_operations`  
4. Submit using `finish_work_order` to complete the task  

**Verification**  
- Confirm `assemble_unit` and `tune_unit` appear in `episode_completed_operations`  
- Ensure no prerequisites were missing (as per acceptance rules)  
- Validate submission succeeds with `finish_work_order`  

**Constraints / Guardrails**  
- Only applicable for `tune_unit` with `assemble_unit` prerequisite  
- Fails if `assemble_unit` is not processed first  
- Does not handle sequential workflows beyond this dependency  

**Output**  
- The specified output `output:tune_unit` produced by the dedicated tool  
- `assemble_unit` output from direct processing as prerequisite
