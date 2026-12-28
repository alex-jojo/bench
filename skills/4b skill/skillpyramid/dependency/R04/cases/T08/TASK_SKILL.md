# Publication Processing Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet groups and generate publication-ready outputs while preserving year-end adjustment batch entries.

## Possible Strategies
1. Expand store, account, and period groups in sequence to materialize required expanded outputs
2. Load account dictionary and map source accounts to reporting lines
3. Index accounts and aggregate to produce store_totals with per-period/store/reporting-line signed totals
4. Validate all required outputs before publication

## Retrieved Lessons
- Group expansion sequence (store → account → period) for dependent outputs
- Data flow ordering: load_dictionary → index_accounts → map_lines → aggregate
- Resource management: monitor work units and release candidates
- Publication requires presence of store_expanded, account_expanded, period_expanded, and store_totals

## Execution Checklist
1. **Expand Store**: Apply `expand_store` to generate store_expanded (required for subsequent steps)
2. **Expand Account**: Apply `expand_account` to generate account_expanded (required for indexing)
3. **Expand Period**: Apply `expand_period` to generate period_expanded (required for indexing)
4. **Load Dictionary**: Apply `load_dictionary` to attach account dictionary
5. **Index Accounts**: Apply `index_accounts` to build account index (requires period_expanded)
6. **Map Lines**: Apply `map_lines` to assign reporting lines (requires dictionary_attached and account_index)
7. **Aggregate**: Apply `aggregate` to produce store_totals (requires mapped_rows)
8. **Validate**: Confirm store_totals and expanded groups are present in available_outputs
9. **Publish**: Apply `publish` when worksheet meets deliverable criteria

## Cautions
- Do not reuse already applied operations (e.g., reapply expand_store after it's been used)
- Preserve year-end adjustment batch entries by avoiding modifications to their entries
- Monitor work unit usage (4 available) and release candidates (1 available)
- If any prerequisite is missing (e.g., dictionary_attached), the candidate is voided
- Publication is only possible when all required outputs (store_totals, expanded groups) are present
- The year-end adjustment batch's separate entries must remain unaltered

Current observations and environment feedback always override this skill.