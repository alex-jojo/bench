# Ledger Close: Period-Store Aggregation with Batch Preservation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial data aggregation by period and store, generating signed totals per reporting line while preserving batch-specific entries.

## Possible Strategies
1. **Load Dictionary**: Attach the account dictionary to enable mapping.
2. **Index Accounts**: Build a batch index for accurate mapping.
3. **Map Lines**: Assign reporting lines to source rows.
4. **Aggregate**: Generate store_totals by period and store, ensuring batch entries remain separate.
5. **Publish**: Submit the worksheet once store_totals is validated.

## Retrieved Lessons
- **data-processing-and-publication-workflow**: Use group expansions and tool sequences for structured outputs.
- **dependency-r02-r05**: Indexing and expanding accounts are critical for mapping.
- **dependency-r02-r06**: Dictionary attachment is required for mapping.
- **dependency-r02-r07**: Sequence of `index_accounts` → `map_lines` → `aggregate` ensures valid totals.
- **dependency-r02-r10**: Pre-expanded groups (period, store) simplify aggregation.

## Execution Checklist
1. **Load Dictionary**  
   - Check if `dictionary_attached` is missing.  
   - Use `load_dictionary` to attach the account dictionary.  

2. **Index Accounts**  
   - Confirm `account_index` is missing.  
   - Apply `index_accounts` to link source accounts to supplier records.  

3. **Map Lines**  
   - Validate `mapped_rows` is missing.  
   - Use `map_lines` to assign reporting lines to source rows.  

4. **Aggregate Data**  
   - Ensure `store_totals` is missing.  
   - Apply `aggregate` with grouping keys: period and store.  

5. **Publish**  
   - Confirm `store_totals` is present and meets deliverable criteria.  
   - Use `publish` to submit the worksheet.  

## Cautions
- **Single-Use Tools**: Do not reapply `load_dictionary`, `index_accounts`, or `aggregate` once performed.  
- **Batch Preservation**: Ensure aggregation respects batch-level entry separation.  
- **Prerequisite Checks**: Missing `dictionary_attached` or `account_index` voids the candidate.  
- **Grouping Keys**: Aggregate must use `period_expanded` and `store_expanded` from starting stock.  

Current observations and environment feedback always override this skill.