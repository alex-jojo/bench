# Reporting Line Mapping with Pre-Expanded Store

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using pre-expanded store groups, account/period expansions, and dictionary attachment to produce `mapped_rows`.

## Possible Strategies
1. Confirm `period_expanded` is available (expand if missing)
2. Load account dictionary (`load_dictionary`)
3. Index accounts (`index_accounts`)
4. Map source rows to reporting lines (`map_lines`)
5. Publish `mapped_rows` when available

## Retrieved Lessons
- **dependency-r04-r10**: Requires account/period expansion and dictionary attachment for mapping
- **dependency-r04-r06**: Uses store expansion and dictionary loading for line assignment
- **expand-store**: Confirms `store_expanded` is already in starting_stock

## Execution Checklist
- [ ] Inspect available_outputs to confirm `period_expanded` exists  
- [ ] Execute `load_dictionary` if `dictionary_attached` is missing  
- [ ] Run `index_accounts` to build account index  
- [ ] Apply `map_lines` using expanded accounts and dictionary  
- [ ] Verify `mapped_rows` appears in available_outputs  
- [ ] Publish worksheet when `mapped_rows` meets deliverable criteria  

## Cautions
- Missing `period_expanded` will block mapping (expand_period required)  
- Dictionary attachment is prerequisite for mapping  
- Work units (4/6 remaining) and calls (6) must be managed carefully  
- Do not reuse operations already performed by supplier or during this order  

Current observations and environment feedback always override this skill.