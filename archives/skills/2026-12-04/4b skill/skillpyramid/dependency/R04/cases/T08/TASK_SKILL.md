# Ledger Close: Period-Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed totals per period, store, and reporting line while preserving year-end adjustment batch entries. Requires group expansions, mapping, and aggregation.

## Possible Strategies
1. **Expand Groups**: Ensure period, store, and account groups are expanded (already available in starting_stock).
2. **Load Dictionary**: Attach account dictionary to enable mapping.
3. **Map Lines**: Assign reporting lines to original postings.
4. **Aggregate**: Produce store_totals by period/store/reporting line.
5. **Publish**: Submit worksheet when store_totals meet deliverable criteria.

## Retrieved Lessons
- **Group Expansion**: Use `expand_store`, `expand_period`, and `expand_account` (already expanded in starting_stock).
- **Mapping**: `map_lines` requires `load_dictionary` and expanded groups (already available).
- **Aggregation**: `aggregate` produces `store_totals` when `mapped_rows` and `dictionary_attached` are present.
- **Resource Management**: Monitor work units (4 available) and avoid irreversible operations.

## Execution Checklist
1. **Check Resources**: Confirm 4 work units and 1 release candidate are available.
2. **Load Dictionary**: Execute `load_dictionary` to attach account dictionary (required for mapping).
3. **Map Lines**: Run `map_lines` to assign reporting lines (requires dictionary and expanded groups).
4. **Aggregate**: Apply `aggregate` to generate `store_totals` (requires mapped rows and dictionary).
5. **Publish**: Use `publish` when `store_totals` contains signed totals per period/store/reporting line.

## Cautions
- **Aggregation Impact**: `aggregate` replaces `mapped_rows` with `store_totals`; ensure year-end adjustments are included in `mapped_rows`.
- **Resource Constraints**: Do not reapply tools already performed by supplier or previous steps.
- **Order Sensitivity**: `load_dictionary` must precede `map_lines` and `aggregate`.
- **Preservation**: Year-end adjustments are preserved in `source_rows` but aggregated into totals per deliverable requirements.

Current observations and environment feedback always override this skill.