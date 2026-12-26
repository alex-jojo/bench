# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign a reporting line to each source account by expanding account and store groups, building an account index, and applying the map_lines tool to generate the required 'mapped_rows' output.

## Possible Strategies
1. **Load Dictionary**: Ensure 'dictionary_attached' is present (already in starting stock).
2. **Expand Groups**: Use 'expand_account' and 'expand_store' to expose groups needed for mapping.
3. **Index Accounts**: Apply 'index_accounts' to link source accounts to supplier records.
4. **Map Lines**: Use 'map_lines' to assign reporting lines after prerequisites are met.
5. **Publish**: Submit the worksheet once 'mapped_rows' is generated.

## Retrieved Lessons
- **Provisional Skill: Reporting-Line Assignment Workflow**: Requires expanding account/store groups before mapping, with 'index_accounts' as a critical prerequisite.
- **tool-driven-output-materialization-and-publication-workflow**: Emphasizes sequential tool application and prerequisite checks.
- **dependency-r07-r05**: Confirms that 'index_accounts' and 'map_lines' are essential for generating 'mapped_rows'.

## Execution Checklist
1. **Verify Dictionary**: Confirm 'dictionary_attached' is present (already in starting stock).
2. **Expand Account Group**: Apply `expand_account` to generate `account_expanded` if missing.
3. **Expand Store Group**: Apply `expand_store` to generate `store_expanded` if missing.
4. **Build Account Index**: Apply `index_accounts` to create `account_index` if missing.
5. **Assign Reporting Lines**: Apply `map_lines` to produce `mapped_rows` once prerequisites are met.
6. **Publish Worksheet**: Use `publish` to submit the worksheet for delivery when `mapped_rows` is present.

## Cautions
- Avoid reapplying tools already performed by the supplier or during this order.
- Ensure no missing prerequisites (e.g., `source_rows`, `account_index`) exist before applying `map_lines`.
- Check available outputs via `inspect` before each step to avoid redundant operations.
- Publication is only valid when `mapped_rows` is explicitly generated and all prerequisites are satisfied.

Current observations and environment feedback always override this skill.