---
name: dependency-r08-r06
description: |
  Mapping Requires Indexing and Dictionary Attachment with Group Expansion
---

### Mapping Requires Indexing and Dictionary Attachment with Group Expansion  
**Purpose**  
Generate `mapped_rows` by sequentially applying `index_accounts`, `load_dictionary`, and `map_lines`, with an optional prerequisite group expansion via `expand-group`.  

**When to Use**  
- When the deliverable is `mapped_rows` and the worksheet lacks required prerequisites.  
- When group expansion (e.g., `account_expanded`, `period_expanded`) is needed before indexing.  

**Inputs / Expected Context**  
- A group type (`period`, `account`, or `store`) to expand (optional).  
- The worksheet must not already contain `account_index`, `dictionary_attached`, or `mapped_rows`.  

**Workflow**  
1. **Expand Group (Optional)**:  
   [reuse skill: expand-group | when: group expansion required | provides: expanded group output]  
   - If a group type is specified, expand it using `expand_*` tool.  
2. **Index Accounts**: Apply `index_accounts` to create `account_index`.  
3. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.  
4. **Map Lines**: Execute `map_lines` to assign reporting lines to source accounts.  
5. **Publish**: Use `publish` to submit the deliverable once `mapped_rows` is complete.  

**Verification**  
- Confirm `account_index` and `dictionary_attached` are present before `map_lines`.  
- Ensure `mapped_rows` appears in `available_outputs` after `map_lines`.  
- Validate group expansion occurs only if explicitly required.  

**Constraints / Guardrails**  
- **Group Expansion**: Only expand groups if explicitly triggered.  
- **Prerequisite Order**: `index_accounts` and `load_dictionary` must precede `map_lines`.  
- **No Redundancy**: This skill does not handle aggregation or publication directly.  

**Output**  
- `mapped_rows` added to `available_outputs` after successful indexing, dictionary attachment, and mapping.
