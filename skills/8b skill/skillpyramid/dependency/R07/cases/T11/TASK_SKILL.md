# Source Posting Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial Data Mapping: Map source rows to reporting lines with period, store, source account, and signed amount fields.

## Possible Strategies
1. Expand required groups (account and store) since period is already expanded
2. Create account index linking source accounts to records
3. Map source rows to reporting lines using expanded groups and account index
4. Publish when mapped_rows contains all required fields

## Retrieved Lessons
- Use group-expansion-indexing-prerequisites for core operations when expanding groups and creating indexes
- Follow dependency-r07-r17 pattern for mapping after expansions/indexing
- Apply dependency-r07-r05 workflow for reporting line assignment with expanded groups

## Execution Checklist
1. Inspect worksheet to confirm period_expanded is available (already in starting stock)
2. Expand account group (expand_account) to produce account_expanded
3. Expand store group (expand_store) to produce store_expanded
4. Index accounts (index_accounts) to produce account_index
5. Map lines (map_lines) to assign reporting lines using store_expanded and account_index
6. Publish (publish) when mapped_rows contains period, store, source account, and signed amount

## Cautions
- Limited work units (2 available) require efficient use of calls
- Must confirm account_expanded and store_expanded are available before mapping
- Period expansion is already provided in starting stock
- Failure to complete prerequisites voids the candidate
- Publish only when all required fields are present in mapped_rows

Current observations and environment feedback always override this skill.