---
name: dependency-w06-r18
description: |
  Execute package_unit directly when prerequisites are met in starting_stock
---

### Packaging-Station Output Dependency with Direct Execution  
**Purpose**  
Produce `package_unit` output directly when its prerequisites are satisfied in starting_stock, bypassing intermediate steps.

**When to Use**  
- When `package_unit` requires direct execution with prerequisites met in starting_stock.  
- After completing `assemble_unit` and `treat_core`, but failing due to unmet dependencies.  

**Inputs / Expected Context**  
- Starting_stock must include `assemble_unit` and `treat_core` outputs.  
- No intermediate processing steps required for `package_unit`.  

**Workflow**  
1. Verify starting_stock contains `assemble_unit` and `treat_core` outputs.  
2. [reuse skill: direct-tool-execution | when: prerequisites are met in starting_stock | provides: direct output production]  
3. Confirm `output:package_unit` availability via `inspect` or terminal success.  

**Verification**  
- Check `available_outputs` for `output:package_unit`.  
- Confirm no prerequisites were missing in starting_stock.  

**Constraints / Guardrails**  
- Only valid when `assemble_unit` and `treat_core` are complete in starting_stock.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Cannot be applied to tools requiring intermediate steps (e.g., `tune_unit`).  
- Requires explicit delegation to `direct-tool-execution` for direct output production.
