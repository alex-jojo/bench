# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source postings with period, store, source account, and signed amount metadata by expanding required groups, mapping lines, and validating outputs.

## Possible Strategies
1. Expand missing groups (account and period) using the `expand-group` pattern
2. Load account dictionary to enable mapping
3. Map lines to original postings to produce `mapped_rows`
4. Validate metadata presence in `mapped_rows` before final submission

## Retrieved Lessons
- Use `expand-group` for account and period expansions when `account_expanded`/`period_expanded` are missing
- Load dictionary via `load_dictionary` before mapping
- Map lines using `map_lines` to produce `mapped_rows` with required metadata
- Verify `mapped_rows` contains period, store, source account, and signed amount fields

## Execution Checklist
1. **Check for missing groups**:  
   - Use `inspect` to confirm `account_expanded` and `period_expanded` are missing

2. **Expand account group**:  
   - Apply `expand-group` with "account" parameter to produce `account_expanded`

3. **Expand period group**:  
   - Apply `expand-group` with "period" parameter to produce `period_expanded`

4. **Load dictionary**:  
   - Execute `load_dictionary` to attach account dictionary

5. **Map lines**:  
   - Run `map_lines` to generate `mapped_rows` with reporting line assignments

6. **Validate metadata**:  
   - Confirm `mapped_rows` contains period, store, source account, and signed amount fields

7. **Publish**:  
   - Execute `publish` when worksheet meets deliverable criteria (4 calls remaining, 2 work units)

## Cautions
- Resource limits: 4 calls and 2 work units available
- Ensure group expansions complete before mapping
- Verify `mapped_rows` contains all required fields before final submission
- Avoid redundant operations - `store_expanded` is already available in starting_stock

Current observations and environment feedback always override this skill.