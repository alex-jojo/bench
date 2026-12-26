---
name: direct-tool-execution
description: |
  Execute a tool directly to produce its output without requiring intermediate steps.
---

### Direct Tool Execution  
**Purpose**  
Produce a target output by directly invoking a tool from starting stock, bypassing prerequisites like calibration or assembly.  

**When to Use**  
- When the target output is a terminal operation with no dependencies.  
- When the required tool’s output is already present in starting stock.  

**Inputs / Expected Context**  
- A tool that can be executed directly (e.g., `treat_core`, `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`).  
- Starting stock must include the tool’s required inputs (if any).  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: tool is directly executable | provides: terminal output]  
2. **Inspect** the workpiece to confirm starting stock state.  
3. **Execute** the tool directly (e.g., `treat_core`, `form_core`).  
4. **Inspect again** to verify the output is available.  
5. **Submit** using `finish_work_order` for local targets or `deliver` for product/delivery orders.  

**Verification**  
- Confirm the tool’s output is present via `inspect`.  
- Ensure no prerequisites (e.g., calibration, assembly) were required.  

**Constraints / Guardrails**  
- Only applicable for tools with no hidden prerequisites.  
- Cannot be used if the tool requires intermediate steps (e.g., `assemble_unit` before `tune_unit`).  
- Starting stock must satisfy all tool-specific input requirements.  

**Output**  
- The tool’s target output (e.g., `output:treat_core`, `output:form_core`).
