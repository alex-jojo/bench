# Process Source Postings for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform hierarchical grouping (period → account → store) and mapping to generate `source_rows` containing period, store, source account, and signed amount per row for publication.

## Possible Strategies
1. **Expand Groups Sequentially**: Start with `expand_account` to materialize `account_expanded`, then `expand_store` to generate `store_expanded`.  
2. **Load Dictionary**: Use `load_dictionary` to attach account dictionaries for accurate line mapping.  
3. **Map Lines**: Apply `map_lines` to assign reporting lines and generate `mapped_rows` (which becomes `source_rows`).  
4. **Publish**: Submit the worksheet once all prerequisites are satisfied.  

## Retrieved Lessons
- **Hierarchical Grouping**: Expand `period`, `account`, and `store` in sequence to ensure required outputs like `store_expanded` are materialized.  
- **Publication Validation**: Ensure `source_rows` is explicitly generated and validated before using `publish`.  

## Execution Checklist
1. **Expand Account Group**: Use `expand_account` to generate `account_expanded` (required for mapping).  
2. **Expand Store Group**: Apply `expand_store` to create `store_expanded` (critical for period/store alignment).  
3. **Load Account Dictionary**: Execute `load_dictionary` to attach account definitions (pre-requisite for `map_lines`).  
4. **Map Lines to Source Rows**: Run `map_lines` to produce `mapped_rows`, which fulfills the target `source_rows`.  
5. **Publish**: Use `publish` only after confirming `source_rows` contains period, store, source account, and signed amount per row.  

## Cautions
- **Single-Use Processing**: Reapplying tools like `expand_account` or `map_lines` voids the candidate.  
- **Prerequisite Checks**: Ensure `account_expanded`, `store_expanded`, and `dictionary_attached` are present before mapping.  
- **Publication Constraints**: `publish` requires explicit validation of `source_rows` (e.g., matching row counts and metadata).  
- **Order Sensitivity**: Group expansions must follow `period → account → store` to avoid candidate voiding.  

Current observations and environment feedback always override this skill.