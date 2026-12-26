---
name: dependency-w03-r13
description: |
  Provisional Skill: Core Formation as a Prerequisite for Assembly with Direct Tool Execution
---

### Provisional Skill: Core Formation as a Prerequisite for Assembly with Direct Tool Execution

**Purpose**  
Ensure `form_core` is executed as a prerequisite for `assemble_unit` using direct tool execution.

**When to Use**  
When assembling a unit requires a formed core, and direct tool execution of `form_core` is needed without prior steps.

**Inputs / Expected Context**  
- `treat_core` output (output:treat_core)  
- `calibrate_bench` output (output:calibrate_bench)  
- No prerequisites for `form_core` execution  

**Workflow**  
1. Execute `treat_core` to produce `output:treat_core`.  
2. Execute `calibrate_bench` to produce `output:calibrate_bench`.  
3. [reuse skill: direct-tool-execution | when: form_core | provides: output:form_core]  
4. Execute `assemble_unit` to produce `output:assemble_unit`.  

**Verification**  
Confirm `output:form_core` is available via inspection before proceeding to `assemble_unit`.  

**Constraints / Guardrails**  
- `form_core` must be executed directly with no prerequisites.  
- `assemble_unit` cannot proceed without `output:form_core`.  
- Only valid tools with direct output generation (no intermediate steps) are allowed.  

**Output**  
The `output:assemble_unit` product, dependent on completed `form_core` execution.
