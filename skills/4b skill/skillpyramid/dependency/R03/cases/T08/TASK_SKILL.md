# Ledger Close: Aggregate Per Period, Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate period-specific store totals while preserving year-end adjustment entries through structured grouping and aggregation.

## Possible Strategies
1. Expand period and store groups to materialize grouping keys.
2. Map source rows to reporting lines if necessary.
3. Apply aggregation with explicit period/store grouping keys.
4. Validate totals ensure year-end adjustments remain as separate entries.

## Retrieved Lessons
- **tool-driven-output-generation**: Apply tools in sequence (expand_store → aggregate) to generate required outputs.
- **dependency-r03-r09**: Use `aggregate` with period/store grouping keys to produce store_totals.
- **dependency-r03-r01**: Expand store group to unlock store_expanded for aggregation.

## Execution Checklist
1. **Verify period_expanded and store_expanded are available** (already in starting stock).
2. **Check if source_rows are properly mapped** (if not, apply `map_lines` to assign reporting lines).
3. **Apply `aggregate` with period and store as grouping keys** to produce store_totals.
4. **Inspect store_totals** to confirm:
   - Signed totals per period/store combination.
   - Year-end adjustments remain as separate entries (not merged).
5. **Publish** when store_totals meet criteria and no irreparable failures occurred.

## Cautions
- **Avoid merging adjustments**: Ensure aggregation parameters exclude year-end adjustments by verifying grouping keys.
- **Single-use rule**: Do not reuse `aggregate` if already applied.
- **Resource constraints**: Use remaining work units efficiently (4 available).
- **Publication validation**: Only publish when store_totals contain signed totals per period/store with adjustments preserved.

Current observations and environment feedback always override this skill.