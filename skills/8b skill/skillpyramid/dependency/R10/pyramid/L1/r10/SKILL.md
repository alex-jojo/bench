---
name: dependency-r10-r10
description: |
  Sequential Processing for Mapped Rows with Reused Group Expansion
---

### Sequential Processing for Mapped Rows with Reused Group Expansion  
**Purpose**  
Produce `mapped_rows` for a reporting-line detail task by reusing a shared group expansion and publication operation, followed by mapping and final submission.

**When to Use**  
When the deliverable requires expanding a grouping key (`store`, `period`, or `account`), mapping lines to reporting structures, and submitting the final result. This skill assumes the shared group expansion operation is already available via `expand-group-and-publish`.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- A specific grouping key (store, period, or account) to expand  
- No prerequisites like `mapped_rows` or `account_index` required for this atomic step  

**Workflow**  
1. **Expand and publish the specified group**:  
   - [reuse skill: expand-group-and-publish | when: expand_group | provides: group_expanded]  
2. **Index accounts**:  
   - Use `index_accounts` to create `account_index` for mapping.  
3. **Map lines**:  
   - Apply `map_lines` to assign reporting lines using `account_index` and expanded group outputs.  
4. **Final submission**:  
   - Use `publish` to submit the completed `mapped_rows` deliverable.  

**Verification**  
Confirm the expanded group outputs (`group_expanded`) are available before mapping. Ensure `mapped_rows` is generated and published successfully.  

**Constraints / Guardrails**  
- **Single Expansion Only**: This operation is strictly for expanding one group. Multiple expansions or additional steps (e.g., `aggregate`) must be handled in separate skills.  
- **No Reusability**: Cannot be applied to workflows requiring intermediate outputs like `store_totals`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `mapped_rows` deliverable and a finalized worksheet ready for submission.
