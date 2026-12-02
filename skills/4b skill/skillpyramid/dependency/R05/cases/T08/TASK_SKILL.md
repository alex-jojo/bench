# Ledger Close: Period-Store-Reporting Total Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed totals per period, store, and reporting line while preserving year-end adjustment entries. Leverages group expansions, dictionary mapping, and aggregation to meet deliverable requirements with minimal calls.

## Possible Strategies
1. **Load Account Dictionary**: Attach the account dictionary to establish mapping relationships.
2. **Index Accounts**: Create a batch index linking source accounts to supplier records.
3. **Map Reporting Lines**: Assign reporting lines to source rows using the dictionary.
4. **Aggregate Totals**: Produce store-level totals by period/reporting line combinations.
5. **Publish**: Submit the worksheet when store_totals meet deliverable criteria.

## Retrieved Lessons
- **Dictionary and Mapping**: `load_dictionary` and `map_lines` are critical for generating `mapped_rows` (dependency-r05-r05).
- **Sequential Expansion**: Group expansions (account, period, store) enable required outputs for publication (group-expansion-and-publication-pattern).
- **Aggregation Workflow**: `aggregate` produces `store_totals` when `dictionary_attached` and `mapped_rows` are present (dependency-r05-r07).

## Execution Checklist
1. **Load Dictionary**  
   - Command: `load_dictionary`  
   - Verify: `dictionary_attached` is present in `available_outputs`.

2. **Index Accounts**  
   - Command: `index_accounts`  
   - Verify: `account_index` is generated and available.

3. **Map Reporting Lines**  
   - Command: `map_lines`  
   - Verify: `mapped_rows` is present and matches expected reporting line assignments.

4. **Aggregate Totals**  
   - Command: `aggregate`  
   - Verify: `store_totals` is produced with signed totals per period/store/reporting line.

5. **Publish**  
   - Command: `publish`  
   - Verify: Worksheet meets deliverable criteria (signed totals, preserved year-end adjustments).

## Cautions
- **Avoid Reuse**: Do not reapply `load_dictionary`, `index_accounts`, or `aggregate` once completed.
- **Preserve Adjustments**: Ensure year-end adjustment entries remain unaltered during aggregation.
- **Order Matters**: Expand groups (account, period, store) before mapping/aggregate to ensure prerequisite outputs are available.
- **Resource Efficiency**: Use only 4 work units (as allowed) to minimize calls and align with "fewest calls" constraint.
- **Check Availability**: Confirm `store_expanded` and `period_expanded` are in starting stock before expanding them manually.

Current observations and environment feedback always override this skill.