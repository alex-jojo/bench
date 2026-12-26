# Prepare Mapped Rows Output for Financial Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `mapped_rows` output by expanding required groups, loading the account dictionary, and mapping original postings to reporting lines, ensuring compliance with the worksheet's state and resource constraints.

## Possible Strategies
1. Expand missing groups (account) to produce `account_expanded` using `expand_account`.
2. Load the account dictionary to produce `dictionary_attached` via `load_dictionary`.
3. Execute `map_lines` to assign reporting lines to postings, generating `mapped_rows`.
4. Verify `mapped_rows` meets delivery requirements before publishing.

## Retrieved Lessons
- **Expand Group**: Use `expand_account` to generate `account_expanded` if missing (confirmed via `inspect`).  
- **Dictionary Attachment**: Load the account dictionary with `load_dictionary` to enable `map_lines`.  
- **Mapping Workflow**: Execute `map_lines` only after `account_expanded` and `dictionary_attached` are confirmed.  

## Execution Checklist
1. **Check for `account_expanded`**:  
   - Use `inspect` to verify `account_expanded` is missing.  
   - If missing, apply `expand_account` to generate it.  

2. **Load Account Dictionary**:  
   - Use `load_dictionary` to attach the dictionary, producing `dictionary_attached`.  

3. **Map Postings to Reporting Lines**:  
   - Execute `map_lines` to assign reporting lines, generating `mapped_rows`.  

4. **Verify Completion**:  
   - Confirm `mapped_rows` is present via `inspect`.  
   - Ensure no prerequisites (e.g., `account_expanded`, `dictionary_attached`) are missing.  

5. **Publish Output**:  
   - Use `publish` to submit the worksheet once `mapped_rows` is validated.  

## Cautions
- **Prerequisite Validation**: Fail if `account_expanded` or `dictionary_attached` is missing before mapping.  
- **Resource Limits**: Ensure remaining calls (≤6) and work units (≤4) are sufficient for all steps.  
- **Avoid Redundancy**: Skip expansions (e.g., `period_expanded`, `store_expanded`) already in `starting_stock`.  
- **Single Use**: Do not reuse tools like `expand_account` after they’ve been applied.  

Current observations and environment feedback always override this skill.