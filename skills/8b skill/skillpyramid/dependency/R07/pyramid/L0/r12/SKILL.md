---
name: dependency-r07-r12
description: |
  Provisional Skill: Prerequisite Dependency for Account Indexing
---

### Provisional Skill: Prerequisite Dependency for Account Indexing

**Supported Rule:**  
To successfully generate the `account_index`, the `dictionary_attached` output must be available prior to invoking the `index_accounts` tool. This is inferred from the failure in trajectory R12, where `index_accounts` was attempted without `dictionary_attached`, leading to a candidate void.  

**Applicability:**  
This rule applies when the target deliverable is `account_index` and the `dictionary_attached` output is not already present in the worksheet. It ensures that the batch index operation does not fail due to missing prerequisites.  

**Unresolved Cases:**  
- **Alternative Explanation:** If `dictionary_attached` were already present in the initial `starting_stock` (not explicitly listed), the failure might stem from another unobserved dependency. However, the trajectory explicitly lists `dictionary_attached` as initially missing, ruling this out in this instance.  
- **Untested Possibility:** The `index_accounts` tool might function without `dictionary_attached` in other contexts, but this trajectory’s failure confirms it is a critical prerequisite here.  

**Observation Cite:**  
Trajectory R12’s step 4 failed with `candidate_void` after attempting `index_accounts` without `dictionary_attached`, establishing the dependency.  

**Actionable Guidance:**  
Always check for `dictionary_attached` availability before invoking `index_accounts` to avoid irreversible failure. This aligns with the tool’s single-use constraint and the observed workflow breakdown.
