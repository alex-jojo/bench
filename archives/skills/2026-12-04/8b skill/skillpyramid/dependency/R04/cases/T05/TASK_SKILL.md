# Reporting-Line Assignment with Store Expansion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using available store expansion and required dictionary attachment, producing the `mapped_rows` output for delivery.

## Possible Strategies
1. Load the account dictionary to enable mapping (`load_dictionary`).  
2. Expand account and period groups to unlock mapping prerequisites (`expand_account`, `expand_period`).  
3. Index source accounts to link postings to reporting lines (`index_accounts`).  
4. Map original postings to reporting lines using expanded data and dictionary (`map_lines`).  
5. Verify `mapped_rows` is available via inspection before publication.  

## Retrieved Lessons
- **dependency-r04-r10**: Requires account/period expansion and dictionary attachment for mapping.  
- **dependency-r04-r17**: Sequences store expansion, dictionary loading, mapping, and aggregation.  
- **dependency-r04-r06**: Uses store expansion and dictionary loading for mapping.  
- **expand-store**: Confirms `store_expanded` is already available in `starting_stock`.  

## Execution Checklist
- **Check Prerequisites**: Confirm `store_expanded` is present in `starting_stock`.  
- **Load Dictionary**: Execute `load_dictionary` to attach the account dictionary.  
- **Expand Groups**: Run `expand_account` and `expand_period` to generate `account_expanded` and `period_expanded`.  
- **Index Accounts**: Apply `index_accounts` to build the account index (`account_index`).  
- **Map Postings**: Use `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.  
- **Verify Output**: Inspect `available_outputs` to confirm `mapped_rows` is generated.  
- **Publish**: Submit the worksheet via `publish` if `mapped_rows` meets deliverable criteria.  

## Cautions
- **Single-Use Processing**: Reapplying any tool voids the candidate.  
- **Prerequisite Order**: Skip store expansion since `store_expanded` is already available.  
- **Resource Limits**: Ensure remaining calls (7) and work units (5) are sufficient for all steps.  
- **Validation**: Always inspect outputs before publication to avoid errors.  

Current observations and environment feedback always override this skill.