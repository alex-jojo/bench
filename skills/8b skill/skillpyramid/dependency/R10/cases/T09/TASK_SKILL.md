# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver original postings with period, store, source account, and signed amount by processing the base worksheet through group expansion and mapping

## Possible Strategies
1. Expand account group to enable indexing
2. Load account dictionary for mapping
3. Index source accounts to create mapping relationships
4. Map original postings to reporting lines
5. Verify all required outputs are available

## Retrieved Lessons
- Use expand-group-and-publish for single group expansion and publication
- Reuse dependency-r10-r05's indexing with group expansion pattern
- Follow map-lines-and-aggregate's mapping and aggregation workflow
- Avoid unnecessary expansions when dictionary attachment suffices (dependency-r10-r09)

## Execution Checklist
1. **Expand Account Group**: 
   - Use `expand_account` to produce `account_expanded`
   - Check `account_expanded` is in `available_outputs` with `inspect`

2. **Load Dictionary**: 
   - Execute `load_dictionary` to attach account dictionary
   - Confirm `dictionary_attached` appears in `available_outputs`

3. **Index Accounts**: 
   - Run `index_accounts` to create `account_index`
   - Verify `account_index` is available via `inspect`

4. **Map Lines**: 
   - Apply `map_lines` to assign reporting lines using `account_index`
   - Ensure `mapped_rows` is generated and valid

5. **Publish**: 
   - Confirm `mapped_rows` is available
   - Use `publish` to submit final output

## Cautions
- Requires 3 work units and 5 calls
- Must expand account group first for indexing
- Avoid expanding multiple groups in single workflow
- Publication ends the order immediately
- Ensure all prerequisites (dictionary, index) are met before mapping
- Do not reuse expand-group-and-publish for period/store expansion here