# Mapping Source Postings to Reporting Lines

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map source postings to reporting lines by expanding account groups, loading the account dictionary, and applying line mapping to generate `mapped_rows` for delivery.

## Possible Strategies
1. Load the account dictionary to enable accurate line assignment
2. Expand the account group to unlock source rows for mapping
3. Map lines using the dictionary and expanded group data
4. Publish the worksheet once `mapped_rows` is confirmed

## Retrieved Lessons
- **Dictionary prerequisite**: `load_dictionary` must precede `map_lines` (from dependency-r04-r05)
- **Group expansion**: Use `expand_account` to generate `account_expanded` before indexing (from dependency-r04-r06)
- **Atomic operations**: Group expansions and dictionary loading are standalone steps (from expand-group)

## Execution Checklist
1. **Check dictionary attachment**:  
   - If `dictionary_attached` is missing, execute `load_dictionary`  
   - Verify `dictionary_attached` appears in `available_outputs`

2. **Expand account group**:  
   - Execute `expand_account` if `account_expanded` is missing  
   - Confirm `account_expanded` is in `available_outputs`  
   - Ensure no existing `account_expanded` from starting stock

3. **Map lines**:  
   - Execute `map_lines` if `mapped_rows` is missing  
   - Verify `mapped_rows` appears in `available_outputs`  
   - Check work units remain ≥1 (max 6 units allowed)

4. **Publish**:  
   - Execute `publish` when:  
     - `mapped_rows` is in `available_outputs`  
     - Remaining calls ≥1  
     - No previous operations have voided the candidate

## Cautions
- **Dictionary dependency**: Missing `dictionary_attached` will block mapping  
- **Group expansion order**: Account expansion must precede indexing  
- **Work unit limits**: Only 6 units available for processing  
- **Single-step reuse**: Cannot combine expansion with mapping in one action  
- **Prerequisite validation**: Always check `available_outputs` before executing  

Current observations and environment feedback always override this skill.