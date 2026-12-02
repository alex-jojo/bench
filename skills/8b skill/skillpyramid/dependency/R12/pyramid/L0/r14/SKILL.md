---
name: dependency-r12-r14
description: |
  Provisional Skill: Avoid Redundant Indexing and Check Prerequisites
---

### Provisional Skill: Avoid Redundant Indexing and Check Prerequisites

**Supported Rules:**  
1. **Prerequisite Check:** Before applying `index_accounts`, verify that the `account_index` is not already present in `starting_stock` or previously generated outputs. Redundant indexing may void the candidate due to prior supplier processing.  
2. **Order Dependency:** Expand account groups (`expand_account`) before indexing to ensure compatibility, but only if `account_index` is not already available.  
3. **Void Risk:** Operations like `index_accounts` may irreversibly void the candidate if applied after supplier-provided outputs or redundant steps.  

**Applicability:**  
This rule applies when the `account_index` is explicitly listed in `starting_stock` or appears in `available_outputs` before `index_accounts` is attempted. It is critical in scenarios where the supplier has already fulfilled parts of the workflow.  

**Unresolved Cases:**  
- **Alternative Prerequisite:** If `dictionary_attached` is required for `index_accounts` (not observed here), its absence could also trigger a failure. This trajectory does not confirm this dependency.  
- **Tool Order Flexibility:** The failure here does not definitively rule out using `index_accounts` in other orders where `account_index` is not pre-existing.  

**Cited Evidence:**  
- Trajectory R14: Attempting `index_accounts` after `expand_account` voided the candidate, suggesting redundancy or prior supplier processing.  
- Observations: `account_index` was in `starting_stock`, implying it was already provided, making `index_accounts` redundant.  

**Note:** This skill is derived from a single trajectory and cannot establish universal rules. Other workflows may require `index_accounts` if `account_index` is not pre-supplied.
