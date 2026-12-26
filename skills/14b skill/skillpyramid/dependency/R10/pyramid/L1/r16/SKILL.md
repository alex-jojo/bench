---
name: dependency-r10-r16
description: |
  Provisional Skill: Index Accounts Before Mapping Lines (with prerequisite validation)
---

### Provisional Skill: Index Accounts Before Mapping Lines

**Supported Rule**:  
This skill enforces the dependency that `index_accounts` must complete before `map_lines` to prevent candidate voiding. The prerequisite validation is now delegated to the shared `inspect-and-validate-prerequisites` skill, which ensures `account_index` exists before proceeding.

**When to Use**  
- When executing `map_lines` after `index_accounts`  
- To ensure `account_index` is available as a prerequisite for `map_lines`  

**Inputs / Expected Context**  
- Worksheet state with `source_rows` available  
- Target operation: `map_lines`  
- Required prerequisite: `account_index` (produced by `index_accounts`)  

**Workflow**  
1. [reuse skill: inspect-and-validate-prerequisites | when: checking prerequisites for map_lines | provides: validation of index_accounts completion]  
2. If `account_index` is confirmed, execute `map_lines`  
3. If `account_index` is missing, skip `map_lines` to avoid voiding the candidate  

**Verification**  
- Confirm `inspect-and-validate-prerequisites` was used to check `account_index` availability  
- Ensure `map_lines` is only executed when `account_index` is present  

**Constraints / Guardrails**  
- Requires `inspect-and-validate-prerequisites` to be available in the skill library  
- Cannot proceed without prerequisite validation to prevent irreversible failures  

**Output**  
A worksheet state where `map_lines` is only executed after `index_accounts` has completed, ensuring `account_index` is available as a prerequisite.
