# Store-Period-Line Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `store_totals` output satisfying the deliverable "Deliver one signed total per period, store and reporting line" by expanding period/store groups, mapping postings to reporting lines, and aggregating totals.

## Possible Strategies
1. Expand period and store groups using direct-group-expansion to establish grouping hierarchies
2. Load account dictionary to enable line mapping
3. Map original postings to reporting lines using account index
4. Aggregate mapped data by period, store, and reporting line

## Retrieved Lessons
- **direct-group-expansion**: Use for single-group expansion without intermediate processing
- **dependency-r11-r07**: Store totals require sequential expansion, indexing, mapping, and aggregation
- **period-expansion-requirement**: Validate period group is outermost remaining group before expansion
- **dependency-r11-r17**: Map lines requires account expansion, dictionary attachment, and index accounts

## Execution Checklist
1. **Expand Period Group**  
   - Use `expand_period` to open period group (required for grouping key)
   - Verify period_expanded output is available

2. **Expand Store Group**  
   - Use `expand_store` to open store group (required for grouping key)
   - Confirm store_expanded output exists

3. **Load Dictionary**  
   - Execute `load_dictionary` to attach account dictionary
   - Ensure dictionary_attached output is present

4. **Index Accounts**  
   - Run `index_accounts` to create account_index linking supplier records to reporting lines
   - Validate account_index output is generated

5. **Map Lines**  
   - Apply `map_lines` to assign reporting lines to source accounts
   - Confirm mapped_rows output matches deliverable requirements

6. **Aggregate Totals**  
   - Execute `aggregate` to produce store_totals with grouping keys: period, store, reporting line
   - Verify store_totals output satisfies deliverable

7. **Publish**  
   - Submit worksheet for publication when all prerequisites are met
   - Confirm remaining work units (≥1) and calls (≥1) before final action

## Cautions
- **Group Hierarchy**: Period must be outermost group before expansion (validate via inspect)
- **Prerequisite Order**: Expand period/store before loading dictionary and mapping
- **Work Unit Limits**: 6 work units available - avoid unnecessary operations
- **Single Use**: Each tool can only be applied once per order
- **Void Risk**: Missing prerequisites (e.g., dictionary) will void processing

Current observations and environment feedback always override this skill.