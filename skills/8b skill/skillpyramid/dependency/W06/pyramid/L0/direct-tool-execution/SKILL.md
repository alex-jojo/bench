---
name: direct-tool-execution
description: |
  Execute a tool directly when its prerequisites are already satisfied in starting_stock.
---

### Direct Tool Execution

**Purpose**  
Produce a tool's output directly when its required inputs are present in starting_stock, bypassing intermediate steps.

**When to Use**  
- When the target output is a tool's direct result (e.g., `treat_core`, `activate_joint`, `calibrate_bench`).  
- When starting_stock contains all prerequisites for the tool.  

**Inputs / Expected Context**  
- A tool name (e.g., `treat_core`, `activate_joint`, `calibrate_bench`).  
- Starting_stock must include all required inputs for the tool.  

**Workflow**  
1. Verify starting_stock contains all prerequisites for the tool.  
2. Execute the tool directly without intermediate steps.  
3. Confirm output availability via `inspect` or terminal success.  

**Verification**  
- Check `available_outputs` for the tool's output (e.g., `output:treat_core`).  
- Confirm no prerequisites were missing in starting_stock.  

**Constraints / Guardrails**  
- Only valid when prerequisites are explicitly met in starting_stock.  
- Single-use: Repeating the tool after success scraps the workpiece.  
- Cannot be applied to tools requiring intermediate steps (e.g., `assemble_unit`).  

**Output**  
- The tool's output (e.g., `output:treat_core`, `output:activate_joint`).

[reuse skill: direct-tool-execution | when: prerequisites are met in starting_stock | provides: direct tool execution]
