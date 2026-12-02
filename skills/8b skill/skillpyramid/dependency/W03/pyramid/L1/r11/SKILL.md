---
name: dependency-w03-r11
description: |
  Execute a single tool directly to produce a core output after validating prerequisite completeness
---

### Provisional Skill: Form Core Dependency with Direct Tool Execution  
**Purpose**  
Execute a single tool directly to produce a core output while validating prerequisite completeness.

**When to Use**  
For tasks requiring direct tool execution for core formation, after confirming all prerequisites are fulfilled.

**Inputs / Expected Context**  
- A valid tool name (e.g., `form_core`, `treat_core`, `assemble_unit`)  
- Completion of all prerequisite operations (e.g., `calibrate_bench`, `tune_unit`, `shape_joint`)  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: direct tool execution required | provides: direct output generation]  
2. Execute the specified tool to produce its target output.  
3. Verify output availability via inspection.  

**Verification**  
Confirm the tool's output (e.g., `output:form_core`, `output:treat_core`, `output:assemble_unit`) is available in `available_outputs` and all prerequisites were completed.  

**Constraints / Guardrails**  
- Prerequisites must be fully completed before direct tool execution.  
- Only tools with direct output generation (no intermediate steps) are valid.  

**Output**  
The target output of the executed tool (e.g., `output:form_core`, `output:treat_core`, `output:assemble_unit`)
