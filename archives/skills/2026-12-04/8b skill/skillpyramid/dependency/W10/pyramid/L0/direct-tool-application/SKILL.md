---
name: direct-tool-application
description: |
  Apply a tool directly when its input is available in starting_stock
---

### Direct Tool Application
**Purpose**  
Execute a tool directly to produce its output when the required input is already present in starting_stock, bypassing intermediate steps.

**When to Use**  
- When the target output is a tool's direct product (e.g., `treat_core`, `activate_joint`, `shape_joint`)  
- When the input for the tool is confirmed available in starting_stock via inspection  
- For local orders requiring only the tool's output without dependencies  

**Inputs / Expected Context**  
- `starting_stock` containing the tool's required input (e.g., `treat_core`, `activate_joint`, or `form_core`)  
- A work order targeting the tool's output (e.g., `output:treat_core`, `output:activate_joint`, or `output:shape_joint`)  

**Workflow**  
1. **Inspect** to confirm the input is available in `starting_stock`.  
2. **Apply the tool** directly to produce its output (e.g., `treat_core`, `activate_joint`, or `shape_joint`).  
3. **Reinspect** to verify the output is in `available_outputs`.  
4. **Submit** via `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm the tool's output appears in `available_outputs` after execution.  
- Ensure no missing prerequisites (e.g., `calibrate_bench` for `form_core`) are required for the tool.  

**Constraints / Guardrails**  
- The input must be explicitly present in `starting_stock`; otherwise, the tool cannot be applied directly.  
- Single-use: Repeating the tool after success scrapes the workpiece.  
- Only applicable to tools with direct outputs (e.g., `treat_core`, `activate_joint`, `shape_joint`).  

**Output**  
The tool's output (e.g., `output:treat_core`, `output:activate_joint`, `output:shape_joint`) ready for submission.
