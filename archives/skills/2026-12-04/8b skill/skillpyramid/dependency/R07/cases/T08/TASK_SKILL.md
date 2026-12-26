# Financial Report Aggregation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Aggregate financial data into store-level totals per period/reporting line while preserving year-end adjustment entries as separate records.

## Possible Strategies
1. Verify dictionary attachment and group expansions are complete
2. Index accounts to link source rows to reporting lines
3. Map source rows to reporting lines using the account index
4. Aggregate mapped data to produce store_totals
5. Publish the final worksheet with signed totals

## Retrieved Lessons
- Use group-expansion-indexing-prerequisites to establish required group expansions and account indexing
- Leverage dependency-r07-r07's aggregation workflow for store_totals generation
- Follow dependency-r07-r17's mapping sequence after completing group expansions

## Execution Checklist
1. **Inspect** available_outputs to confirm dictionary_attached is present (required for mapping)
2. **Load_dictionary** if dictionary_attached is missing from available_outputs
3. **Index_accounts** to create account_index (initially_missing_outputs requires this)
4. **Map_lines** using account_index and dictionary_attached to generate mapped_rows
5. **Aggregate** to produce store_totals from mapped_rows
6. **Publish** when store_totals appears in available_outputs and task_success is active

## Cautions
- Missing dictionary_attachment or account_index voids the order
- Preserve year-end adjustments as separate entries in source_rows
- Resource limits: 4 work units required for aggregation, 6 calls available
- Cannot reuse expanded groups or account_index after they're consumed
- Verify all prerequisites (expanded groups, account_index) before mapping

Current observations and environment feedback always override this skill.