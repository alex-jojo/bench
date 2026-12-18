# Ledger Close - Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate signed store totals per period and reporting line by expanding worksheet groups, mapping accounting lines, and aggregating data using available tools.

## Possible Strategies
1. Load account dictionary to enable indexing (load_dictionary)
2. Build account index linking source accounts to records (index_accounts)
3. Expand store group to access source rows (expand_store)
4. Map reporting lines to postings using indexed accounts (map_lines)
5. Aggregate mapped data into store totals (aggregate)
6. Publish final worksheet with signed totals

## Retrieved Lessons
- **Dictionary attachment** (load_dictionary) is prerequisite for account indexing
- **Account indexing** (index_accounts) must precede line mapping
- **Store expansion** (expand_store) unlocks source rows needed for mapping
- **Aggregation** (aggregate) requires both account index and mapped rows
- **Publication** (publish) finalizes the worksheet and ends the order

## Execution Checklist
1. **Verify base worksheet** is available (starting_stock includes base_worksheet)
2. **Load dictionary** (load_dictionary) if dictionary_attached not present
3. **Index accounts** (index_accounts) to create account_index
4. **Expand store** (expand_store) to generate store_expanded
5. **Map lines** (map_lines) using account_index and store_expanded
6. **Aggregate** (aggregate) with mapped_rows to produce store_totals
7. **Publish** (publish) when store_totals is available

## Cautions
- Missing prerequisites (e.g., dictionary_attached) will prevent indexing and mapping
- Expansion operations only affect outermost groups
- Aggregation replaces previous mapped_rows output
- Publication finalizes the worksheet and ends the order
- Maximum 8 calls allowed; optimize step order to stay within limit

Current observations and environment feedback always override this skill.