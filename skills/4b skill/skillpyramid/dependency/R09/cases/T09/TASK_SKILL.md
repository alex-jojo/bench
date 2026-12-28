# Source Posting Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet groups and mappings to deliver original postings with period, store, source account, and signed amount metadata per row.

## Possible Strategies
1. Expand account, period, and store groups to expose hierarchical data
2. Map lines to assign reporting lines using account dictionary
3. Validate outputs before publication
4. Follow expansion order: store → period → account

## Retrieved Lessons
- Account expansion (account_expanded) is required for publication (dependency-r09-r18)
- Store, period, and account expansions must be applied in sequence (dependency-r09-r08)
- Map_lines directly produces mapped_rows when preceded by dictionary loading (dependency-r09-r06)
- Publication requires all three expansions and mapped_rows (dependency-r09-r20)

## Execution Checklist
1. [Check] Confirm account_expanded is available (required for publication)
2. [Expand] Apply expand_store to expose store group
3. [Expand] Apply expand_period to expose period group
4. [Expand] Apply expand_account to expose account group
5. [Check] Verify store_expanded, period_expanded, and account_expanded are present
6. [Map] Apply map_lines to assign reporting lines to source postings
7. [Check] Confirm mapped_rows contains period, store, account, and amount data
8. [Publish] Submit worksheet using publish when all requirements are met

## Cautions
- Do not reapply already-performed operations (voids candidate)
- Ensure account_expanded is present before publication
- Expansion order matters: store → period → account
- Map_lines requires dictionary_attached (load_dictionary must be applied first)
- Publication fails if any required output (source_rows, account_expanded) is missing
- Work units and release candidates are limited - plan operations efficiently