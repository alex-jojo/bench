# Ledger Close: Source Posting Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process a financial worksheet to deliver structured source postings with period, store, source account, and signed amount details per original posting.

## Possible Strategies
1. **Expand hierarchical groups** (period, store, account) to expose data for mapping.
2. **Map lines** to assign reporting structure using the account dictionary.
3. **Validate output** structure before publication.
4. **Publish** when the worksheet meets deliverable criteria.

## Retrieved Lessons
- **Group Expansion Order**: Expand `expand_period`, `expand_store`, and `expand_account` in sequence to ensure dependency chains (dependency-r01-r03).
- **Minimal Call Efficiency**: Avoid redundant operations; focus on required expansions (dependency-r01-r03).
- **Output Validation**: Ensure `source_rows` are preserved or explicitly generated before publication (dependency-r01-r20).

## Execution Checklist
1. **Check Available Outputs**: Confirm `period_expanded`, `store_expanded`, and `account_expanded` are present (required for mapping).
2. **Expand Groups**: 
   - Apply `expand_period` to open the period group.
   - Apply `expand_store` to open the store group.
   - Apply `expand_account` to open the account group.
3. **Attach Dictionary**: Use `load_dictionary` if `dictionary_attached` is not pre-loaded.
4. **Map Lines**: 
   - Apply `map_lines` to assign reporting lines to source accounts (requires `dictionary_attached` and `account_expanded`).
5. **Validate Output**: Ensure `source_rows` contain period, store, source account, and signed amount details.
6. **Publish**: Submit the worksheet for publication once all prerequisites are met.

## Cautions
- **Avoid Redundant Expansions**: Do not reapply already expanded groups (single-use rule).
- **Preserve Source Rows**: Ensure `source_rows` are not overwritten by aggregation or mapping steps.
- **Work Unit Management**: Monitor remaining work units to avoid irreversible errors.
- **Publication Criteria**: Double-check that `source_rows` meet the target requirements before publishing.

Current observations and environment feedback always override this skill.