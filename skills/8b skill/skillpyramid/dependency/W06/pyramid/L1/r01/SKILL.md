---
name: dependency-w06-r01
description: |
  Skill: Direct Treated Core Production with Reused Tool Execution
---

### Skill: Direct Treated Core Production  
**Purpose**  
Produce `output:treat_core` directly when prerequisites are satisfied in starting_stock using a reusable tool execution pattern.  

**When to Use**  
- When the target output is `output:treat_core` and starting_stock contains all required inputs.  
- For local orders requiring direct core treatment without intermediate steps.  

**Inputs / Expected Context**  
- Starting_stock must include all prerequisites for `treat_core` (no prior processing operations).  
- No intermediate outputs (e.g., `form_core`) present in starting_stock.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: prerequisites are met | provides: direct tool output]  
2. Confirm `output:treat_core` availability via `inspect` or terminal success.  
3. Submit work order with `finish_work_order` once output is validated.  

**Verification**  
- Check `available_outputs` for `output:treat_core`.  
- Ensure no prerequisites were missing in starting_stock.  

**Constraints / Guardrails**  
- Only valid when prerequisites are explicitly met in starting_stock.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Cannot be applied to tools requiring intermediate steps (e.g., `assemble_unit`).  

**Output**  
- `output:treat_core` produced directly from starting_stock via `treat_core` tool.
