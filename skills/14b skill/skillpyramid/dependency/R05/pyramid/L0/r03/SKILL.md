---
name: dependency-r05-r03
description: |
  Provisional Skill: **Expand Store Group to Materialize Store Key**
---

### Provisional Skill: **Expand Store Group to Materialize Store Key**

**Supported Rule**:  
When the required deliverable is `store_expanded` (as in this task), the necessary step is to apply the `expand_store` tool. This action produces the `store_expanded` output, which satisfies the target of materializing the store key on the worksheet. The trajectory confirms this via successful execution of `expand_store` followed by `publish`.

**Applicability**:  
This rule applies when the target explicitly requires `store_expanded` and no prior expansions or dependencies (e.g., `source_rows`) are already present. In this case, `expand_store` was the final expansion needed before publication.

**Unresolved Cases**:  
- **Untested Possibilities**: Could `store_expanded` be achieved through alternative methods (e.g., combining `map_lines` with `aggregate`)? The evidence does not rule this out, but the toolset defines `expand_store` as the sole producer of `store_expanded`.  
- **Ruled-Out Cases**: The trajectory confirms that `expand_account` and `expand_period` alone are insufficient to meet the deliverable, as they do not produce `store_expanded`.  

**Caveats**:  
This skill is provisional and derived from a single trajectory (R03). While the evidence supports `expand_store` as a necessary step here, other scenarios might require different sequences or dependencies (e.g., if `source_rows` were missing). Always verify prerequisites and tool outputs in new contexts.
