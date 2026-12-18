---
name: dependency-w06-r15
description: |
  Calibrate Bench Using Direct Tool Execution
---

### Provisional Skill: Calibrate Bench Directly

**Purpose**  
Calibrate the bench using the direct tool execution pattern when prerequisites are satisfied in starting_stock.

**When to Use**  
- When the target output is `output:calibrate_bench`.  
- When starting_stock contains all prerequisites for the `calibrate_bench` tool.  

**Inputs / Expected Context**  
- The `calibrate_bench` tool must be executable directly, with no required intermediate steps.  
- Starting_stock must include all prerequisites for the tool.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: target is calibrate_bench | provides: direct output production]  
2. Confirm `output:calibrate_bench` is available via `inspect` or terminal success.  

**Verification**  
- Check `available_outputs` for `output:calibrate_bench`.  
- Ensure no prerequisites were missing in starting_stock.  

**Constraints / Guardrails**  
- Only valid when `calibrate_bench` is the sole operation.  
- Relies on `direct-tool-execution` for direct output production.  
- Single-use: Repeating the tool after success scraps the workpiece.  

**Output**  
- `output:calibrate_bench` produced directly from starting_stock.
