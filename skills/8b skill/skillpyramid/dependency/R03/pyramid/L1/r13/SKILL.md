---
name: dependency-r03-r13
description: |
  Analyze period expansion prerequisites and failure conditions using the expand-group skill
---

### Provisional Skill: Period Expansion Prerequisites and Failure Analysis

**Purpose**  
Analyze the conditions required for successful period expansion and identify failure scenarios when using the expand-group skill.

**When to Use**  
Use this skill when evaluating period expansion prerequisites or diagnosing failures after attempting to expand the period group via the expand-group skill.

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and any required preconditions (e.g., `dictionary_attached` for account expansion).  
- The group to expand must be specified as "period" for this skill.  

**Workflow**  
1. [reuse skill: expand-group | when: period expansion needed | provides: period_expanded]  
2. Verify the output `period_expanded` is available in `available_outputs`.  
3. If the expansion fails irreversibly, analyze the missing prerequisites (e.g., unexpanded account/store groups, missing data).  
4. Document failure conditions and their impact on subsequent steps.  

**Verification**  
Check if `period_expanded` appears in `available_outputs` after the expand-group operation. If not, investigate prerequisite failures.  

**Constraints / Guardrails**  
- This skill is narrow and focuses solely on period expansion prerequisites.  
- It cannot handle multiple group expansions or workflows requiring additional steps (e.g., mapping, indexing).  
- Failure to meet prerequisites for `expand-group` (e.g., missing unexpanded groups) terminates the work order.  

**Output**  
Analysis of period expansion success/failure conditions and the resulting `period_expanded` output (if successful).
