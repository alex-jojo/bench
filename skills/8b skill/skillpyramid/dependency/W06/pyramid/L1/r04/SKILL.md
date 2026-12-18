---
name: dependency-w06-r04
description: |
  Direct Shaping from Activated Joint using Reused Tool Execution
---

### Direct Shaping from Activated Joint  
**Purpose**  
Produce `output:shape_joint` directly when `output:activate_joint` is present in starting_stock, leveraging the `direct-tool-execution` skill for bypassing intermediate steps.  

**When to Use**  
- When the target output is `output:shape_joint` and `output:activate_joint` exists in starting_stock.  
- For workflows requiring direct tool execution without calibration or core treatment steps.  

**Inputs / Expected Context**  
- `output:activate_joint` must be present in starting_stock.  
- No intermediate steps (e.g., calibration, core treatment) are required for this workflow.  

**Workflow**  
1. Confirm `output:activate_joint` is available in starting_stock.  
2. [reuse skill: direct-tool-execution | when: output:activate_joint is present | provides: shape_joint]  
3. Verify `output:shape_joint` is available via `inspect` or terminal success.  

**Verification**  
- Check `available_outputs` for `output:shape_joint`.  
- Confirm no intermediate tools (e.g., `calibrate_bench`, `form_core`) were executed.  

**Constraints / Guardrails**  
- Only valid when `output:activate_joint` is explicitly present in starting_stock.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Cannot be applied to workflows requiring secondary outputs (e.g., packaging).  
- Must delegate to `direct-tool-execution` for direct output production.  

**Output**  
- `output:shape_joint` produced directly via tool execution.
