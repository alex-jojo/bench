# Reporting-Line Assignment for Mapped Rows  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `mapped_rows` by expanding account groups to materialize `source_rows` and applying mapping logic, ensuring prerequisites are validated before each step.  

## Possible Strategies  
1. Validate prerequisites using `inspect` to confirm `source_rows` availability.  
2. Expand the account group via `expand_account` if `source_rows` is missing.  
3. Apply `map_lines` to assign reporting lines to `source_rows`.  
4. Publish once `mapped_rows` is available.  

## Retrieved Lessons  
- **dependency-r10-r10**: `map_lines` requires `source_rows` from `expand_account` to produce `mapped_rows`.  
- **dependency-r10-r05**: Indexing and expanding groups are prerequisites for mapping, but only if `source_rows` is missing.  
- **dependency-r10-r06**: Validate prerequisites explicitly before executing operations to avoid voiding the candidate.  

## Execution Checklist  
1. **Inspect** the worksheet to confirm `source_rows` is not already present in `starting_stock` (initially missing per observation).  
2. **Execute `expand_account`** to generate `source_rows` if missing.  
   - This is critical as `map_lines` depends on `source_rows` (per `dependency-r10-r10`).  
3. **Apply `map_lines`** to `source_rows` to produce `mapped_rows` (required deliverable).  
4. **Publish** once `mapped_rows` is available, ensuring no further processing is needed.  

## Cautions  
- Avoid applying `map_lines` without validated `source_rows` (will void the candidate).  
- Skip redundant operations like `index_accounts` or `load_dictionary` if not required for the deliverable (as per `dependency-r10-r06`).  
- Monitor `work_units` and `remaining_calls` to prevent exhaustion during expansion/mapping.  

Current observations and environment feedback always override this skill.