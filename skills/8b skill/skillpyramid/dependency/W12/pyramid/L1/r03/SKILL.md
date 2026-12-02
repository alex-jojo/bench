---
name: dependency-w12-r03
description: |
  Complete a local order by reusing the direct-tool-execution skill for terminal operations
---

### Local Order Direct Execution

**Purpose**  
Complete a local order by reusing the direct-tool-execution skill for terminal operations that produce specific outputs directly from starting stock.

**When to Use**  
- For local orders requiring a single terminal output (e.g., `output:activate_joint`).  
- When the tool’s output is producible directly from starting stock without prerequisites.  

**Inputs / Expected Context**  
- A tool from the set: `treat_core`, `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`.  
- Starting stock must satisfy the tool’s input requirements.  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: tool requires direct execution | provides: terminal output]  
2. **Submit** using `finish_work_order` to accept the deliverable.  

**Verification**  
- Confirm the tool’s output (e.g., `output:activate_joint`) is available via `inspect`.  
- Ensure no intermediate steps (e.g., calibration, assembly) were executed.  

**Constraints / Guardrails**  
- Only applicable for tools with no hidden prerequisites.  
- Cannot be used if the tool requires prior processing (e.g., `assemble_unit` before `tune_unit`).  

**Output**  
- The tool’s target output (e.g., `output:activate_joint`).
