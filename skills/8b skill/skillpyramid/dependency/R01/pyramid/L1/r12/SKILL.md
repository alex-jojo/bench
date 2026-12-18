---
name: dependency-r01-r12
description: |
  Provisional Skill: Dictionary Attachment Dependency
---

### Provisional Skill: Dictionary Attachment Dependency  
**Supported Rule**: Loading the `dictionary_attached` output requires prerequisite steps to be completed before attempting the `load_dictionary` tool.  
**Applicability**: This rule applies when the `load_dictionary` tool fails irreversibly, as observed in trajectory R12. The failure suggests missing prerequisites (e.g., unprocessed account indexing or unexpanded groups) or missing inputs (e.g., the dictionary file itself).  
**Unresolved Cases**:  
- **Untested Possibility**: The dictionary might require additional preprocessing (e.g., validation) before attachment.  
- **Ruled Out**: The failure in R12 invalidates the hypothesis that `load_dictionary` can succeed without prior expansion of account/store groups or completion of `index_accounts`.  
**Alternative Explanations**:  
1. The dictionary file was not supplied in `starting_stock`, making `load_dictionary` infeasible.  
2. The `load_dictionary` tool depends on an unlisted prerequisite (e.g., a specific account format).  
**Observation Cite**: Trajectory R12's `load_dictionary` step resulted in an irreversible failure, confirming that missing dependencies or inputs can void the candidate.  

This skill emphasizes the necessity of verifying prerequisite outputs (e.g., `account_expanded`, `index_accounts`) before attempting `load_dictionary`, while preserving ambiguity around unobserved edge cases.

[reuse skill: expand-group | when: group expansion prerequisites | provides: period_expanded/store_expanded/account_expanded]
