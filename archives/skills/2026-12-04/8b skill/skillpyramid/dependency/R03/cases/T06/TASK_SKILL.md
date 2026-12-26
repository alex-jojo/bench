# Generate Store Totals for Period-Store-Reporting Line Deliverables

## Purpose
Produce the `store_totals` deliverable by sequencing account expansion, indexing, period expansion, mapping, and aggregation to generate totals per period, store, and reporting line.

## Possible Strategies
1. Confirm `store_expanded` and `base_worksheet` are available from starting_stock
2. Expand account group to create `account_expanded` (required for indexing)
3. Build `account_index` to link source accounts to supplier records
4. Expand period group to create `period_expanded` (required for mapping)
5. Map lines to postings using `map_lines` with indexed accounts and expanded period
6. Aggregate mapped rows to produce `store_totals` with period-store-reporting line breakdown
7. Publish final output using `publish` tool

## Retrieved Lessons
- **dependency-r03-r07**: Requires `expand_account` → `index_accounts` → `map_lines` → `aggregate` sequence for totals generation
- **period-expansion-requires-account-expansion**: Period expansion depends on prior account expansion
- **expand-account**: Ensures single-use account expansion prerequisite
- **dependency-r03-r05**: Mapping requires indexing and period expansion as critical prerequisites

## Execution Checklist
1. **Inspect** worksheet to confirm `store_expanded` and `base_worksheet` are available  
   - Command: `inspect`  
   - Verify: `available_outputs` includes `store_expanded` and `base_worksheet`

2. **Expand account group** to generate `account_expanded`  
   - Command: `expand_account`  
   - Verify: `account_expanded` appears in `available_outputs`

3. **Index accounts** to create `account_index`  
   - Command: `index_accounts`  
   - Verify: `account_index` is now available

4. **Expand period group** to generate `period_expanded`  
   - Command: `expand_period`  
   - Verify: `period_expanded` appears in `available_outputs`

5. **Map lines** to postings using indexed accounts and expanded period  
   - Command: `map_lines`  
   - Verify: `mapped_rows` is now available

6. **Aggregate** mapped rows to produce `store_totals`  
   - Command: `aggregate`  
   - Verify: `store_totals` appears in `available_outputs`

7. **Publish** final output for delivery  
   - Command: `publish`  
   - Verify: `store_totals` is submitted successfully

## Cautions
- Ensure `account_expanded` is available before expanding period (prerequisite dependency)
- Monitor remaining work units (6 available) and calls (8 remaining) throughout processing
- If any step fails (e.g., missing prerequisites), the entire candidate is voided
- Do not reuse `expand_account` after it's been applied (single-use constraint)
- Confirm `store_expanded` from starting_stock is valid before proceeding