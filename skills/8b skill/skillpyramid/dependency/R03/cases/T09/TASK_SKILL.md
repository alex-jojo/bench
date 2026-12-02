# Source Posting Extraction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract source postings with period, store, source account, and signed amount from the base worksheet by expanding hierarchical groups and mapping data.

## Possible Strategies
1. Expand account group to enable account-level indexing
2. Load account dictionary for mapping accuracy
3. Index source accounts using expanded account data
4. Expand period and store groups for full contextual grouping
5. Map original postings to required format using indexed accounts and expanded periods
6. Verify all prerequisites before final publication

## Retrieved Lessons
- **dependency-r03-r08**: Group expansions (account/period/store) are prerequisites for source_rows publication
- **period-expansion-requires-account-expansion**: Period expansion depends on completed account expansion
- **dependency-r03-r10**: Mapping requires account expansion, indexing, and period expansion in sequence

## Execution Checklist
1. **Check Initial State**: Confirm `account_expanded`, `period_expanded`, `store_expanded` are missing from `available_outputs`
2. **Expand Account Group**: Apply `expand_account` tool (1 call, 1 work unit)
3. **Load Dictionary**: Apply `load_dictionary` tool (1 call, 0 work units)
4. **Index Accounts**: Apply `index_accounts` tool (1 call, 1 work unit)
5. **Expand Period**: Apply `expand_period` tool (1 call, 1 work unit)
6. **Map Lines**: Apply `map_lines` tool (1 call, 1 work unit)
7. **Verify Outputs**: Confirm `mapped_rows` appears in `available_outputs`
8. **Publish**: Use `publish` tool to submit deliverable (1 call, 0 work units)

## Cautions
- Work units are limited (3 available); optimize by reusing existing outputs
- Ensure all group expansions (account/period/store) are completed before mapping
- Do not apply expansion tools if their outputs already exist
- Verify `mapped_rows` is available before publishing
- Remaining calls: 5 (this skill uses 6 calls, so use judiciously)

Current observations and environment feedback always override this skill.