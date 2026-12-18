# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process a base worksheet with an expanded store group to deliver source postings containing period, store, source account, and signed amount for each original posting.

## Possible Strategies
1. Confirm store expansion is already available from starting_stock
2. Expand account group to enable indexing
3. Build account index linking source accounts to records
4. Map original postings to reporting lines
5. Verify source_rows are available for publication

## Retrieved Lessons
- **expand-group-and-publish**: Use atomic group expansion with immediate publication
- **dependency-r10-r05**: Index accounts after group expansion
- **map-lines-and-aggregate**: Map lines using account index and expanded groups

## Execution Checklist
1. **Verify prerequisites**: 
   - Confirm `store_expanded` is in `available_outputs` from starting_stock
   - Check `base_worksheet` is loaded
2. **Expand account group**:
   - Execute `expand_account` to generate `account_expanded`
   - Immediately publish after expansion
3. **Build account index**:
   - Execute `index_accounts` to create `account_index`
4. **Map lines**:
   - Execute `map_lines` using `account_index` and expanded group outputs
   - Confirm `mapped_rows` appears in `available_outputs`
5. **Final verification**:
   - Use `inspect` to confirm `source_rows` is available
   - Ensure work units (2 remaining) are sufficient for final steps
6. **Publish**:
   - Execute `publish` when worksheet meets deliverable requirements

## Cautions
- **Order dependency**: Account expansion must precede indexing
- **Prerequisite validation**: Ensure `account_expanded` is available before indexing
- **Work unit monitoring**: 2 work units remain for final steps
- **Irreversible publication**: Final `publish` ends the order immediately
- **Output verification**: Confirm `source_rows` appears in `available_outputs` before final submission

Current observations and environment feedback always override this skill.