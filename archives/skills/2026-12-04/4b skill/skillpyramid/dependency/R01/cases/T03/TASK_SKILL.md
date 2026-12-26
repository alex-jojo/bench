# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account by expanding store groups, attaching the account dictionary, and applying the mapping tool to generate `mapped_rows`, then publish the worksheet.

## Possible Strategies
1. Expand the store group to access source rows (`expand_store`).  
2. Attach the account dictionary (`load_dictionary`).  
3. Expand the account group to expose account data (`expand_account`).  
4. Apply the mapping tool (`map_lines`) to assign reporting lines.  
5. Publish the worksheet once `mapped_rows` is generated.  

## Retrieved Lessons
- **`load_dictionary` is necessary** for mapping lines (dependency-r01-r05).  
- **`expand_account` is required** to expose account data for mapping (dependency-r01-r05).  
- **`map_lines` directly produces `mapped_rows`** (dependency-r01-r05).  
- **Publication is valid** when `mapped_rows` is available (dependency-r01-r05).  

## Execution Checklist
1. **Expand store group** (`expand_store`) to materialize `source_rows` (required for mapping).  
2. **Load account dictionary** (`load_dictionary`) to ensure mapping logic is available.  
3. **Expand account group** (`expand_account`) to expose account data.  
4. **Map lines** (`map_lines`) to assign reporting lines, producing `mapped_rows`.  
5. **Publish** (`publish`) once `mapped_rows` is confirmed in `available_outputs`.  

## Cautions
- Ensure `source_rows` are available after expanding the store group.  
- Verify the account dictionary is attached before mapping.  
- Do not reapply `map_lines` after it has been used, as it is single-use.  
- If `store_expanded` or `account_expanded` are missing, expand them first.  
- Publication is only valid when `mapped_rows` is present and the worksheet meets deliverable criteria.  

Current observations and environment feedback always override this skill.