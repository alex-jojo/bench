---
name: direct-tool-execution
description: |
  Execute a tool directly when its prerequisites are already satisfied, bypassing intermediate steps.
---

### Direct Tool Execution  
**Purpose**  
Initiate a tool operation without requiring additional preprocessing, assuming all prerequisites are already met.  

**When to Use**  
When the target output is directly producible by a tool (e.g., `treat_core`, `form_core`, `activate_joint`, `shape_joint`) and no intermediate steps are needed.  

**Inputs / Expected Context**  
- The tool’s required outputs must already be present in `available_outputs` (from starting_stock or prior processing).  
- No missing prerequisites for the tool’s execution.  

**Workflow**  
1. Confirm the tool’s prerequisites are fulfilled via `inspect`.  
2. Run the tool directly using its designated operation (e.g., `treat_core`, `form_core`).  
3. Validate the output is added to `available_outputs`.  

**Verification**  
Check that the tool’s output appears in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Processing is single-use; repeating a completed operation scraps the workpiece.  
- Requires explicit confirmation that prerequisites are met (e.g., via `inspect`).  

**Output**  
The tool’s designated output (e.g., `output:treat_core`, `output:form_core`) is added to `available_outputs`.

[reuse skill: direct-tool-execution | when: tool prerequisites are met | provides: direct tool execution]
