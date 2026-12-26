---
name: dependency-w03-r14
description: |
  Provisional Skill: Assemble Unit Prerequisites with Direct Tool Execution
---

### Provisional Skill: Assemble Unit Prerequisites with Direct Tool Execution  
**Purpose**  
Prepare the workpiece for unit assembly by executing required tools directly when prerequisites are met.

**When to Use**  
When assembling a unit requires direct tool execution for its target output, with no intermediate processing steps needed.

**Inputs / Expected Context**  
- A valid tool name (e.g., `assemble_unit`)  
- No pre-requisite outputs required for direct execution  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: direct tool execution needed | provides: target output]  
2. Verify output availability via inspection to confirm successful execution.  

**Verification**  
Confirm the `assemble_unit` output is available in `available_outputs` after direct execution.  

**Constraints / Guardrails**  
- Direct execution assumes prerequisites are already fulfilled by prior steps.  
- If prerequisites are missing, this operation will fail and require re-evaluation of dependencies.  

**Output**  
The target output of the executed tool (`output:assemble_unit`)
