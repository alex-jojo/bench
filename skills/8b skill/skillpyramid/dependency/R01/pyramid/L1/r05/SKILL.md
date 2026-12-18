---
name: dependency-r01-r05
description: |
  Provisional Skill: Reporting-Line Mapping Workflow with Group Expansion Reuse
---

### Provisional Skill: Reporting-Line Mapping Workflow with Group Expansion Reuse  
**Supported Rules**:  
1. **Dictionary Attachment**: `load_dictionary` must be executed first to attach the account dictionary, ensuring mapping tools have access to account definitions.  
2. **Group Expansion**: [reuse skill: expand-group | when: account expansion required | provides: account_expanded] is required to expose source rows (`source_rows`) needed for `map_lines`. This step is critical when `source_rows` are initially missing.  
3. **Mapping Dependency**: `map_lines` depends on both `account_index` (supplied in `starting_stock`) and `source_rows` (uncovered by group expansion).  
4. **Publication Timing**: `publish` can be executed immediately after `map_lines` if `mapped_rows` is the sole required output, avoiding unnecessary intermediate steps.  

**Applicability**:  
- Valid for workflows requiring `mapped_rows` as the final output, where `source_rows` are not preloaded.  
- Assumes `account_index` is already available in `starting_stock`.  

**Unresolved Cases**:  
- **Alternative Path**: Could `map_lines` be executed without group expansion if `source_rows` were already present? This remains untested.  
- **Order Flexibility**: Might other group types (e.g., `period`, `store`) require substitutions? The evidence does not rule this out.  

**Citations**:  
- Trajectory **R05** demonstrates success with `load_dictionary → [reuse skill: expand-group] → map_lines → publish`.  
- Observations confirm `source_rows` became available after group expansion, validating its necessity in this case.  

**Note**: This skill is context-specific to the "Reporting-line detail" task and does not generalize to all workflows.
