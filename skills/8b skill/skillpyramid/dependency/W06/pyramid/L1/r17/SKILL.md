---
name: dependency-w06-r17
description: |
  Produce the tuning-station output (`output:tune_unit`) by leveraging the `direct-tool-execution` skill when prerequisites are satisfied in starting_stock.
---

### Provisional Skill: Tuning-Station Output Production with Direct Execution

**Purpose**  
Produce the tuning-station output (`output:tune_unit`) by leveraging the `direct-tool-execution` skill when prerequisites are satisfied in starting_stock.

**When to Use**  
- When tuning-station output is required and prerequisites are already met in starting_stock.  
- When executing `tune_unit` directly is valid based on available inputs.  

**Inputs / Expected Context**  
- Starting_stock must include all prerequisites for `tune_unit` (e.g., `form_core`, `activate_joint`, `shape_joint`, `assemble_unit`, `treat_core`).  
- No intermediate steps required for `tune_unit` execution.  

**Workflow**  
1. Verify starting_stock contains all prerequisites for `tune_unit`.  
2. [reuse skill: direct-tool-execution | when: tune_unit prerequisites are met | provides: direct output]  
3. Confirm output availability via `inspect` or terminal success.  

**Verification**  
- Check `available_outputs` for `output:tune_unit`.  
- Ensure no prerequisites were missing in starting_stock.  

**Constraints / Guardrails**  
- Only valid when prerequisites are explicitly met in starting_stock.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Depends on `direct-tool-execution` for direct execution logic.  

**Output**  
- The tuning-station output (`output:tune_unit`).
