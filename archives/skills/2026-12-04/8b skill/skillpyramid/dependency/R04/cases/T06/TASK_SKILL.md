# Ledger Close: Store Totals Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate store-level financial totals per period and reporting line by expanding necessary groups, mapping postings to reporting lines, and aggregating results.

## Possible Strategies
1. Expand missing account and period groups (if not already in starting_stock)
2. Load account dictionary for mapping reference
3. Map source rows to reporting lines using expanded groups and dictionary
4. Aggregate mapped rows into store-level totals
5. Verify outputs match deliverable requirements before publication

## Retrieved Lessons
- **dependency-r04-r17**: Store expansion must precede dictionary loading and mapping
- **dependency-r04-r10**: Mapping requires account/period expansion and dictionary attachment
- **expand-store**: Store expansion is already available in starting_stock
- **dependency-r04-r06**: Dictionary loading enables accurate line assignment

## Execution Checklist
1. **Check prerequisites**:  
   - Confirm `store_expanded` is available (from starting_stock)  
   - Verify `account_expanded` and `period_expanded` are present (if not, expand them)  
   - Ensure `dictionary_attached` is available (load if missing)

2. **Execute operations**:  
   - [inspect] Verify available_outputs contains required preconditions  
   - [load_dictionary] Attach account dictionary (if not already attached)  
   - [map_lines] Assign reporting lines to postings using expanded groups and dictionary  
   - [aggregate] Generate store_totals from mapped_rows  

3. **Validation**:  
   - [inspect] Confirm `store_totals` appears in available_outputs  
   - Verify totals match target format: signed values per period, store, and reporting line  

4. **Final step**:  
   - [publish] Submit worksheet with `store_totals` when requirements are met  

## Cautions
- Avoid redundant expansions of already available `store_expanded`  
- Ensure dictionary attachment precedes mapping operations  
- Monitor work units: aggregation consumes 1 work unit  
- Do not apply operations with missing prerequisites (voids candidate)  
- Check remaining_calls before final publication  

Current observations and environment feedback always override this skill.