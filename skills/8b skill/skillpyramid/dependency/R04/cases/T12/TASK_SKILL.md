# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map original postings to reporting lines using account and period expansions, dictionary attachment, and ensure preservation of year-end adjustment entries as required.

## Possible Strategies
1. Expand account and period groups to unlock mapping prerequisites.
2. Use existing dictionary attachment from starting_stock.
3. Apply map_lines to assign reporting lines while preserving separate entries.
4. Validate output completeness before publication.

## Retrieved Lessons
- **dependency-r04-r10**: Requires account/period expansion and dictionary attachment for mapping.
- **dependency-r04-r06**: Store expansion is optional but may be needed for downstream aggregation.
- **expand-store**: Confirms store expansion enables processing but is not mandatory here.

## Execution Checklist
- **Confirm account_expanded and period_expanded are missing** (initially_missing_outputs includes these).
- **Execute `expand_account`** to generate `account_expanded` (1 call, 1 work unit).
- **Execute `expand_period`** to generate `period_expanded` (1 call, 1 work unit).
- **Verify `dictionary_attached` is present** from starting_stock (no action needed).
- **Apply `map_lines`** to assign reporting lines using expanded accounts, periods, and dictionary (1 call, 1 work unit).
- **Inspect `available_outputs`** to confirm `mapped_rows` is generated (costs 0 work units).
- **Publish** when `mapped_rows` meets deliverable criteria (costs 0 work units).

## Cautions
- **Work unit limit**: Expanding account/period and mapping uses all 3 work units. Avoid additional operations.
- **Preservation requirement**: Ensure `map_lines` does not merge year-end adjustment entries. Verify output structure matches requirements.
- **No store expansion**: Since `store_expanded` is already in starting_stock, skip unnecessary store expansion steps.
- **Single-use processing**: Reapplying any tool voids the candidate. Proceed sequentially.

Current observations and environment feedback always override this skill.