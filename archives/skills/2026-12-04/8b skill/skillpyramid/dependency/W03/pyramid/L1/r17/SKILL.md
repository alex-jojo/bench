---
name: dependency-w03-r17
description: |
  Skill: Packaging-Station Output Dependency with Direct Tool Execution
---

### Skill: Packaging-Station Output Dependency with Direct Tool Execution  
**Purpose**  
Address packaging-station output dependency by first executing required prerequisites via direct tool execution, then completing the packaging step.

**When to Use**  
For product orders targeting `output:package_unit` that require prerequisite processing of `tune_unit`.

**Inputs / Expected Context**  
- A valid workpiece containing `treat_core` and `form_core` from starting stock  
- Sufficient work units for both direct tool execution and packaging operation  

**Workflow**  
1. [reuse skill: direct-tool-execution | when: tune_unit | provides: tune_unit]  
   Execute the `tune_unit` tool directly to produce its output without prerequisites.  
2. Run the `package_unit` tool using the now-available `tune_unit` output.  
3. Verify both `tune_unit` and `package_unit` outputs are in `available_outputs` via inspection.  

**Verification**  
Confirm `output:tune_unit` and `output:package_unit` appear in `available_outputs` after execution.  

**Constraints / Guardrails**  
- Requires explicit execution of `tune_unit` before `package_unit`  
- Work units must cover both direct tool execution and packaging operation  
- No alternative dependencies are assumed beyond documented prerequisites  

**Output**  
The `package_unit` output, produced after successful execution of required prerequisites
