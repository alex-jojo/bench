# Source Posting Extraction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount by expanding account, store, and period groups, then mapping lines to finalize the deliverable.

## Possible Strategies
1. Expand account, store, and period groups sequentially using direct-group-expansion to expose required dimensions.
2. Map lines to original postings using `map_lines` to assign reporting lines and finalize source_rows.
3. Validate all required fields (period, store, source account, signed amount) are present in mapped_rows before publication.

## Retrieved Lessons
- **direct-group-expansion**: Expand groups directly without intermediate steps when deliverable requires expanded group outputs.
- **dependency-r11-r08**: Expand all three groups (account, store, period) before publication when deliverable requires period/store/account details.
- **dependency-r11-r07**: Use group expansion as foundational step before mapping and aggregation.

## Execution Checklist
- **Confirm base_worksheet is available** (initially provided).
- **Expand account group**: Use `expand_account` to produce `account_expanded`.
- **Expand store group**: Use `expand_store` to produce `store_expanded`.
- **Expand period group**: Use `expand_period` to produce `period_expanded`.
- **Map lines**: Apply `map_lines` to generate `mapped_rows` linking postings to reporting lines.
- **Verify source_rows**: Ensure `mapped_rows` contains period, store, source account, and signed amount for each posting.
- **Publish**: Submit worksheet with valid `mapped_rows` matching deliverable criteria.

## Cautions
- **Group Expansion Order**: Missing any group expansion (account/store/period) prevents successful publication.
- **No Redundant Steps**: Avoid unnecessary operations like aggregation (`aggregate`) as deliverable does not require totals.
- **Mapping Prerequisites**: Ensure all group expansions are complete before applying `map_lines`.
- **Work Unit Limits**: Monitor remaining work units (3 available) to avoid failed processing steps.

Current observations and environment feedback always override this skill.