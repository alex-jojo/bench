# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using group expansion, dictionary loading, account indexing, and line mapping to produce `mapped_rows` as the deliverable.

## Possible Strategies
1. Expand account group to unlock source data (`expand_account`)
2. Load account dictionary for mapping reference (`load_dictionary`)
3. Build account index linking supplier records to reporting lines (`index_accounts`)
4. Map original postings to reporting lines using expanded data (`map_lines`)
5. Validate `mapped_rows` availability before publication

## Retrieved Lessons
- **expand-group**: Use `expand_account` to unlock account-level source data
- **dependency-r03-r10**: Sequentially expand account/period groups, build index, then map lines
- **dependency-r03-r15**: Map postings using expanded group outputs and dictionary linkage
- **dependency-r03-r17**: Apply `map_lines` after completing `index_accounts` and `dictionary_attached`

## Execution Checklist
1. **Expand Account Group**  
   - Action: `expand_account`  
   - Verify: `account_expanded` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

2. **Load Account Dictionary**  
   - Action: `load_dictionary`  
   - Verify: `dictionary_attached` appears in `available_outputs`  
   - Cost: 1 call, 0 work units  

3. **Build Account Index**  
   - Action: `index_accounts`  
   - Verify: `account_index` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

4. **Map Postings to Lines**  
   - Action: `map_lines`  
   - Verify: `mapped_rows` appears in `available_outputs`  
   - Cost: 1 call, 1 work unit  

5. **Publish Deliverable**  
   - Action: `publish`  
   - Verify: `mapped_rows` is the only output in `available_outputs`  
   - Cost: 1 call, 0 work units  

## Cautions
- Missing `dictionary_attached` or expanded group outputs voids the workflow
- Operations must be applied in strict order; reordering invalidates processing
- Monitor work units (6 available) and remaining calls (8) to avoid resource exhaustion
- Do not apply `aggregate` or other tools that produce non-mapped outputs
- Ensure `account_expanded` is available before loading dictionary or building index
- Publication ends the order immediately upon successful delivery