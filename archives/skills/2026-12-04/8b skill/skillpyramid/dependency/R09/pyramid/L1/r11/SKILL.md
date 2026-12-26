---
name: dependency-r09-r11
description: |
  Validate period expansion prerequisites before delegating to expand-group
---

### Skill: Period Expansion Prerequisite Validator  
**Purpose**: Confirm required conditions for period expansion before invoking the shared `expand-group` skill.  

**When to Use**:  
- When expanding the period group requires prerequisite checks (e.g., dictionary attachment, mapping completeness).  
- Before applying `expand_period` to avoid unnecessary failures.  

**Inputs / Expected Context**:  
- Worksheet state with potential missing dependencies (e.g., `dictionary_attached`, `mapped_rows`).  
- Explicit intent to expand the period group.  

**Workflow**:  
1. Use `inspect` to verify the period group is not already expanded.  
2. Confirm `dictionary_attached` exists (from `load_dictionary`) and `mapped_rows` are available (from `map_lines`).  
3. [reuse skill: expand-group | when: period expansion required | provides: period_expanded]  
4. Validate the output `period_expanded` is generated successfully.  

**Verification**:  
- Check that `period_expanded` appears in available_outputs after execution.  
- Ensure no prerequisite failures occurred before delegating to `expand-group`.  

**Constraints / Guardrails**:  
- Only valid for period-specific expansion workflows.  
- Relies on `expand-group` to handle the actual expansion logic.  
- Fails if prerequisites like `dictionary_attached` are missing.  

**Output**:  
- The `period_expanded` output from `expand-group`, confirming successful expansion.
