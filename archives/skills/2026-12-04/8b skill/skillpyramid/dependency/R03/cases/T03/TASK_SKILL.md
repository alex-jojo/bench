# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `mapped_rows` output by expanding the account group, building an account index, and mapping original postings to reporting lines. This workflow ensures all prerequisites are met before finalizing the deliverable.

## Possible Strategies
1. Expand the account group to generate `account_expanded` (required for indexing).  
2. Build the `account_index` to link source accounts to supplier records.  
3. Apply `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.  
4. Validate `mapped_rows` completeness before publishing.  

## Retrieved Lessons
- **dependency-r03-r17**: Use `expand_account` → `index_accounts` → `map_lines` for sequential processing.  
- **dependency-r03-r15**: Ensure `map_lines` executes by prioritizing account expansion.  
- **dependency-r03-r05**: Indexing and account expansion are mandatory prerequisites for mapping.  

## Execution Checklist
- **Check** `account_expanded` is not already present in `available_outputs`.  
- **Apply** `expand_account` to generate `account_expanded`.  
- **Check** `account_expanded` is available in `available_outputs`.  
- **Apply** `index_accounts` to produce `account_index`.  
- **Check** `account_index` is available in `available_outputs`.  
- **Apply** `map_lines` to generate `mapped_rows`.  
- **Check** `mapped_rows` is present in `available_outputs`.  
- **Publish** the worksheet using `publish` once `mapped_rows` is confirmed.  

## Cautions
- Missing prerequisites (e.g., `account_expanded`) void the candidate.  
- Single-use operations: Reapplying any step ends the order.  
- Limited work units (6) and calls (8): Optimize sequencing to avoid resource exhaustion.  
- Skip `aggregate` unless store totals are explicitly required (not needed here).  

Current observations and environment feedback always override this skill.