---
name: direct-processing-with-prerequisite
description: |
  Execute a tool directly when a prerequisite is already present in starting_stock, then submit the result
---

### Direct Processing with Prerequisite  
**Purpose**  
Apply a tool directly to produce a target output when its prerequisite is already available in starting_stock, followed by submission via `finish_work_order`.  

**When to Use**  
- The target output is explicitly listed in `starting_stock`  
- No intermediate processing steps are required for the target  
- The tool's `produces` field matches the required output  

**Inputs / Expected Context**  
- `starting_stock` contains the prerequisite output  
- The target output is defined in the work order  
- No prior operations have been executed  

**Workflow**  
1. **Prerequisite Check**: Verify the prerequisite output exists in `starting_stock` via inspection.  
2. **Direct Tool Use**: Execute the tool associated with the target output (e.g., `treat_core`, `form_core`, `activate_joint`).  
3. **Inspection Confirmation**: Confirm the target output is available in `available_outputs` and track completed operations.  
4. **Submission**: Use `finish_work_order` to submit the output, ending the work order.  

**Verification**  
- Inspection confirms the target output is present in `available_outputs`.  
- `finish_work_order` successfully accepts the output without errors.  
- No redundant operations are performed (e.g., reprocessing already present outputs).  

**Constraints / Guardrails**  
- **No Reprocessing**: If the target output is already in `starting_stock`, skip tool execution and submit directly.  
- **Single-Step Requirement**: This pattern only applies to outputs requiring no intermediate steps (e.g., `treat_core` alone).  
- **Tool-Specific**: The tool must match the target output in its `produces` field (e.g., `activate_joint` → `output:activate_joint`).  
- **No Dependencies**: The prerequisite must be explicitly present in `starting_stock`; dependencies on other outputs (e.g., `calibrate_bench`) invalidate this pattern.  

**Output**  
- The target output (e.g., `output:treat_core`, `output:form_core`, `output:activate_joint`)  
- Completion of the work order via `finish_work_order`
