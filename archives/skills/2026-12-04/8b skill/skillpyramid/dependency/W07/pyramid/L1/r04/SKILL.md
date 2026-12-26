---
name: dependency-w07-r04
description: |
  Produce shaped joint output by reusing direct-tool-execution for joint shaping when activated joint is available
---

### Provisional Skill: Direct Joint Shaping from Activated Joint  
**Purpose**  
Produce the shaped joint output by reusing the direct-tool-execution atomic skill when the activated joint is available in starting_stock.  

**When to Use**  
When the target requires the shaped joint output and the activated joint is present in `available_outputs` without needing intermediate steps.  

**Inputs / Expected Context**  
- `available_outputs` contains the **activated joint** from starting_stock.  
- No missing prerequisites for `shape_joint` execution.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: activated joint is present | provides: shaped joint]  
2. Confirm the **shaped joint** output appears in `available_outputs` via `inspect`.  
3. If the target is solely the **shaped joint**, use `finish_work_order` to submit.  

**Verification**  
Validate the **shaped joint** output is in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Single-use processing: Repeating `shape_joint` after completion scraps the workpiece.  
- Requires explicit confirmation of prerequisites via `inspect` before reuse.  

**Output**  
The **shaped joint** output is added to `available_outputs`, meeting the target requirement.
