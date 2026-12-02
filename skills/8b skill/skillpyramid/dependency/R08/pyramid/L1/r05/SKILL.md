---
name: dependency-r08-r05
description: |
  Provisional Skill: **Mapping Requires Dictionary and Store Expansion**
---

### Provisional Skill: **Mapping Requires Dictionary and Store Expansion**

**Purpose**  
Perform mapping tasks by first attaching the account dictionary and expanding the store group, then assigning reporting lines to original postings.

**When to Use**  
- When the deliverable requires mapping (`mapped_rows`) with store-specific reporting lines.  
- When the worksheet lacks the store expansion (`store_expanded`) prerequisite.  

**Inputs / Expected Context**  
- The worksheet must not already contain `store_expanded` in `available_outputs`.  
- The account dictionary must be attached via `load_dictionary` before mapping.  

**Workflow**  
1. **Attach Dictionary**: Use `load_dictionary` to produce `dictionary_attached`, ensuring the account dictionary is available for mapping.  
2. **Expand Store**: [reuse skill: expand-group | when: store expansion needed | provides: store_expanded]  
   - This delegates to the `expand-group` skill to expand the store group, producing `store_expanded`.  
3. **Map Lines**: Apply `map_lines` to assign reporting lines, using `dictionary_attached` and `store_expanded` as prerequisites.  
4. **Publish**: Finalize with `publish` once `mapped_rows` is generated.  

**Verification**  
- Confirm `store_expanded` appears in `available_outputs` after expansion.  
- Ensure `mapped_rows` is produced and ready for publication.  

**Constraints / Guardrails**  
- **Group Expansion**: The `expand-group` skill ensures the store group is the outermost remaining group.  
- **Prerequisite Order**: `load_dictionary` must precede `map_lines`; `store_expanded` is required for mapping.  
- **No Redundancy**: This skill does not handle aggregation or higher-level logic—only mapping with store-specific expansion.  

**Output**  
- `mapped_rows` generated via `map_lines`, dependent on `dictionary_attached` and `store_expanded`.
