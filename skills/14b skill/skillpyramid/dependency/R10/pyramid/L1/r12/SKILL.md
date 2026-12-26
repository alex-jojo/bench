---
name: dependency-r10-r12
description: |
  Provisional Skill: Load Dictionary Before Indexing Accounts (with prerequisite validation)
---

### Provisional Skill: Load Dictionary Before Indexing Accounts

**Observations from Trajectory R12**  
- The `index_accounts` operation failed when executed without first attaching the account dictionary via `load_dictionary`.  
- The required output `account_index` was never completed despite expanding `account_expanded` and `source_rows`.  

**Established Rule**  
To produce the `account_index`, the account dictionary must be attached to the workbook using `load_dictionary` before invoking `index_accounts`. This ensures the mapping of source accounts to supplier keys is possible.  

**Workflow**  
1. [reuse skill: inspect-and-validate-prerequisites | when: validating prerequisite for index_accounts | provides: ensuring dictionary_attached is present]  
2. Execute `load_dictionary` to attach the account dictionary to the workbook.  
3. Confirm `dictionary_attached` is available in `available_outputs`.  
4. Execute `index_accounts` to generate the `account_index`.  

**Verification**  
- Confirm `dictionary_attached` is present before `index_accounts` execution.  
- Ensure `account_index` is successfully produced after prerequisite validation.  

**Constraints / Guardrails**  
- Skip `index_accounts` if `dictionary_attached` is missing to avoid voiding the candidate.  
- Avoid redundant checks for `dictionary_attached` beyond the shared validation step.  

**Output**  
A worksheet state where `account_index` is only generated after confirming `dictionary_attached` is present via prerequisite validation.
