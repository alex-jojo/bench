# Reporting Line Assignment Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data mapping for financial postings with account index and dictionary prerequisites  

## Possible Strategies  
1. Expand store groups to expose source rows (missing in initial observation)  
2. Apply line mapping using pre-attached account_index and dictionary_attached  
3. Verify output completeness with preserved adjustment entries  
4. Submit final worksheet via publish  

## Retrieved Lessons  
- From "Index Accounts, Expand Store, Map Lines, Publish" (dependency-r07-r05):  
  "Sequential processing of expansion, mapping, and publication is critical when source_rows are missing"  
- From "Avoid Reusing Pre-Attached Dictionary" (dependency-r07-r14):  
  "Dictionary validation confirmed before mapping operations"  

## Execution Checklist  
1. [Check] Confirm source_rows availability (missing in initial observation)  
2. [Action] Execute expand_store to unlock source_rows (prerequisite for map_lines)  
3. [Action] Apply map_lines using existing account_index and dictionary_attached  
4. [Check] Confirm mapped_rows output matches required format with preserved adjustment entries  
5. [Action] Execute publish when deliverable is complete (no further processing needed)  

## Cautions  
- Do not reuse pre-attached dictionary if store expansion is required  
- Ensure year-end adjustment entries remain unaltered during mapping  
- Monitor work_units (max 3) and remaining_calls (max 5) during execution  
- Verify account_index validity before mapping (already present in starting_stock)  

Current observations and environment feedback always override this skill.