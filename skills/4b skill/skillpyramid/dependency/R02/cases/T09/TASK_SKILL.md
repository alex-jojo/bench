# Source Posting Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to include period, store, source account, and signed amount details by expanding group hierarchies, indexing accounts, and publishing the final worksheet.

## Possible Strategies
1. Expand period, store, and account groups to materialize grouping metadata.
2. Index accounts to link source accounts to supplier records.
3. Map lines to assign reporting lines to original postings.
4. Publish the worksheet once all required outputs are generated.

## Retrieved Lessons
- **Group Hierarchy Initialization**: Expand period, store, and account groups to enable downstream processing (expand_period, expand_store, expand_account).
- **Account Indexing**: Use `index_accounts` to build a batch index for source account mapping (index_accounts).
- **Line Mapping**: Apply `map_lines` after account indexing to assign reporting lines (map_lines).
- **Worksheet Structure**: Expanding all three groups allows publication of the "Source posting register" deliverable (dependency-r02-r08).

## Execution Checklist
1. **Expand Groups**: Apply `expand_period`, `expand_store`, and `expand_account` to materialize group hierarchies.  
2. **Validate Expansion**: Use `inspect` to confirm `period_expanded`, `store_expanded`, and `account_expanded` are available.  
3. **Index Accounts**: Run `index_accounts` to generate `account_index`.  
4. **Map Lines**: Execute `map_lines` to produce `mapped_rows` with reporting lines assigned.  
5. **Publish**: Submit the worksheet using `publish` when `source_rows` (with period, store, account, and signed amount) are present.  

## Cautions
- Avoid reapplying expansions on already expanded groups (e.g., `expand_account` after `account_expanded`).  
- Ensure `index_accounts` is applied before `map_lines` to avoid missing prerequisites.  
- Monitor work units and release candidates to avoid exceeding limits.  
- If `inspect` reveals missing outputs (e.g., `account_expanded`), resequence expansions before proceeding.  

Current observations and environment feedback always override this skill.