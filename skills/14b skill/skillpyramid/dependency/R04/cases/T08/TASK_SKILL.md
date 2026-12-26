# Year-End Adjustment Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Financial-worksheet-aggregation: Generate store_totals containing one signed total per period-store-reporting line combination while preserving year-end adjustment entries.

## Possible Strategies
1. Verify dictionary attachment and account indexing prerequisites
2. Map source rows to reporting lines
3. Aggregate mapped data by period/store/reporting line
4. Publish final store_totals

## Retrieved Lessons
- **Group Expansion Sequence**: Expand nested groups in store → account → period order if needed, but avoid redundant expansions already present in starting_stock.
- **Mapping Requirements**: Mapping requires preceding expansions (store/account/period) and dictionary attachment to ensure valid reference keys.
- **Reporting Line Workflow**: Index accounts, load dictionary, then map lines to achieve reporting-line detail.

## Execution Checklist
1. **Verify Prerequisites**:
   - Confirm `dictionary_attached` via `load_dictionary` if missing (required before mapping).
   - Confirm `account_index` via `index_accounts` if missing (may be needed for mapping accuracy).

2. **Map Source Rows**:
   - Apply `map_lines` to assign reporting lines to source postings. Ensure year-end adjustment entries remain as separate entries with equal signed amounts.

3. **Aggregate Mapped Data**:
   - Use `aggregate` with grouping keys: period, store, reporting line. Ensure preservation of year-end adjustment entries during aggregation.

4. **Publish Final Output**:
   - Confirm `store_totals` appears in `available_outputs` and meets the target criteria before using `publish`.

## Cautions
- **Preservation Constraint**: Year-end adjustment entries must remain as separate entries with equal signed amounts during mapping and aggregation.
- **Work Unit Budget**: Only 4 work units available. Avoid redundant expansions (store/account/period already in starting_stock).
- **Prerequisite Validation**: `load_dictionary` must precede `map_lines`. `index_accounts` may be needed if `account_index` is missing.
- **Output Verification**: Confirm `store_totals` contains one signed total per period-store-reporting line combination before publication.

Current observations and environment feedback always override this skill.