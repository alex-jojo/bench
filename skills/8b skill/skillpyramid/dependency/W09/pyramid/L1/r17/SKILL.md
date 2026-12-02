---
name: dependency-w09-r17
description: |
  Provisional Skill: Packaging Requires Tuning and Core Treatment
---

### Provisional Skill: Packaging Requires Tuning and Core Treatment  
**Purpose**  
Execute packaging workflow requiring both tuning and core treatment operations.  

**When to Use**  
- When `output:package_unit` is the target and `tune_unit`/`treat_core` prerequisites are needed.  

**Inputs / Expected Context**  
- Starting stock must include prerequisites for `treat_core` and `tune_unit` (if applicable).  
- No prior `output:treat_core` or `tune_unit` in starting stock unless explicitly allowed.  

**Workflow**  
1. [reuse skill: treat-core-operation | when: core treatment required | provides: treat_core]  
2. Run `tune_unit` tool to generate `output:tune_unit`.  
3. Run `package_unit` tool requiring `tune_unit` and `treat_core` as prerequisites.  
4. Verify outputs via inspection.  

**Verification**  
- Confirm `output:treat_core` and `output:tune_unit` in `available_outputs`.  
- Ensure `output:package_unit` is produced and recorded in `episode_completed_operations`.  

**Constraints / Guardrails**  
- Single-use: Repeating any operation after success scraps the workpiece.  
- Prerequisite enforcement: Missing `treat_core` or `tune_unit` causes workflow failure.  

**Output**  
- `output:package_unit` produced by the packaging station.
