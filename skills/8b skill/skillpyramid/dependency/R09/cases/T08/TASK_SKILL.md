# Deliver Signed Totals Per Period, Store, and Reporting Line

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate store_totals by period, store, and reporting line while preserving year-end adjustment entries as separate records with signed amounts.

## Possible Strategies
1. Expand required groups (store, period, account) if missing
2. Load account dictionary to enable mapping
3. Map source rows to reporting lines using expanded accounts
4. Aggregate mapped rows into store_totals with grouping keys
5. Publish final worksheet with required outputs

## Retrieved Lessons
- Use `expand-group` for store/period/account expansion when missing
- Load dictionary before mapping lines
- Map lines after group expansions complete
- Aggregate only mapped rows for totals
- Preserve adjustment entries by not aggregating them separately

## Execution Checklist
1. **Check for missing expansions**:
   - Use `inspect` to verify `store_expanded`, `period_expanded`, and `account_expanded` are available
   - If missing, apply `expand-store`, `expand-period`, and `expand-account` respectively

2. **Load account dictionary**:
   - Execute `load_dictionary` to attach account dictionary
   - Confirm `dictionary_attached` appears in available_outputs

3. **Map source rows to reporting lines**:
   - Run `map_lines` with `source_rows` and `account_expanded`
   - Verify `mapped_rows` is generated

4. **Aggregate mapped rows**:
   - Use `aggregate` to produce `store_totals` grouped by period, store, and reporting line
   - Ensure year-end adjustments remain as separate entries in the output

5. **Publish final worksheet**:
   - Confirm `store_totals` is present and matches target format
   - Execute `publish` to submit deliverable

## Cautions
- Avoid redundant expansions already performed by the supplier
- Verify work units (4 remaining) and calls (6 remaining) before processing
- Ensure mapping occurs after dictionary attachment and group expansions
- Preserve adjustment entries by not applying separate aggregation rules
- Check for prerequisite outputs before each operation to avoid voiding candidates