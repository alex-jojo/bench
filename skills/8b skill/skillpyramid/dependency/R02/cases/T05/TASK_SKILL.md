# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by mapping original postings to reporting lines after completing dictionary attachment, account indexing, and group expansions.

## Possible Strategies
1. Load dictionary and index accounts to create `dictionary_attached` and `account_index`
2. Expand store and account groups (period already expanded in starting_stock)
3. Map postings to reporting lines using `map_lines`
4. Publish `mapped_rows` once complete

## Retrieved Lessons
- Use `load_dictionary` and `index_accounts` first to ensure foundational outputs
- Expand groups in period → store → account order (period already expanded)
- Validate `source_rows` exists before mapping (implied by expanded groups)
- Avoid redundant operations to prevent workflow voiding

## Execution Checklist
- **Check Prerequisites**: Confirm `base_worksheet` and `period_expanded` are available
- **Load Dictionary**: Apply `load_dictionary` if `dictionary_attached` not present
- **Index Accounts**: Apply `index_accounts` if `account_index` not present
- **Expand Groups**: 
  - Apply `expand_store` if `store_expanded` missing
  - Apply `expand_account` if `account_expanded` missing
- **Map Lines**: Apply `map_lines` only after `dictionary_attached` and `account_index` are confirmed
- **Verify Output**: Check `mapped_rows` appears in `available_outputs` via `inspect`
- **Publish**: Use `publish` when `mapped_rows` is validated

## Cautions
- Fails if any prerequisite outputs are missing
- Cannot reapply `load_dictionary` or `index_accounts` after initial use
- Ensure group expansion order follows period → store → account
- Monitor remaining calls (7) and work units (5) to avoid exceeding limits
- Skip redundant expansions if corresponding outputs already exist

Current observations and environment feedback always override this skill.