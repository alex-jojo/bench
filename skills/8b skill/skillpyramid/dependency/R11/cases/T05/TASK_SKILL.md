# Reporting-Line Assignment with Group Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings by leveraging existing account expansion, loading the account dictionary, and applying line mapping to generate `mapped_rows` for publication.

## Possible Strategies
1. Load the account dictionary to establish mapping framework.
2. Use existing `account_expanded` output to build the account index.
3. Map lines to original postings using `map_lines` with the dictionary and index.
4. Publish `mapped_rows` once complete.

## Retrieved Lessons
- **dependency-r11-r17**: Reuse existing `account_expanded` instead of re-expanding accounts. Avoid aggregation tools like `aggregate` that produce incompatible outputs.
- **direct-group-expansion**: Confirm `account_expanded` is already present in starting_stock, eliminating the need for redundant expansion.
- **dependency-r11-r06**: Prioritize loading the dictionary and indexing accounts before mapping lines.

## Execution Checklist
1. **Check Prerequisites**:  
   - Confirm `account_expanded` is available (already in starting_stock).  
   - Ensure no missing prerequisites like `dictionary_attached` or `account_index`.  

2. **Load Dictionary**:  
   Use `load_dictionary` to attach the account dictionary, producing `dictionary_attached`.  

3. **Index Accounts**:  
   Execute `index_accounts` with `account_expanded` to generate `account_index` linking source accounts to reporting lines.  

4. **Map Lines**:  
   Apply `map_lines` using `account_index` and `dictionary_attached` to assign reporting lines to source postings, producing `mapped_rows`.  

5. **Publish**:  
   Call `publish` once `mapped_rows` is generated and validated.  

## Cautions
- **No Redundant Expansion**: Skip `expand_account` since `account_expanded` is already in starting_stock.  
- **Dictionary Dependency**: Fail if `load_dictionary` is not executed before `index_accounts` or `map_lines`.  
- **Prerequisite Order**: Ensure `account_index` is created before `map_lines` to avoid voiding the candidate.  
- **Resource Limits**: Monitor work units (5 available) and remaining calls (7) to avoid exceeding limits during mapping or publication.  

Current observations and environment feedback always override this skill.