# Reporting-Line Assignment Workflow with Group Expansion Prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings using expanded group data and an account index, ensuring all prerequisites are met before mapping.

## Possible Strategies
1. Verify period_expanded is available (already in starting_stock)
2. Expand account and store groups to create account_expanded/store_expanded outputs
3. Build account_index using index_accounts tool
4. Load account dictionary with load_dictionary tool
5. Map source rows to reporting lines using map_lines tool
6. Publish mapped_rows as final output

## Retrieved Lessons
- Use expand_account, expand_store, and index_accounts to create required prerequisites
- Load dictionary before mapping to ensure account mapping framework is established
- Validate account_index and dictionary_attached availability before executing map_lines
- Monitor work units and remaining calls throughout processing

## Execution Checklist
1. **Verify period_expanded availability** (already in starting_stock)
2. **Expand account group** (execute `expand_account`) - produces account_expanded
3. **Expand store group** (execute `expand_store`) - produces store_expanded
4. **Build account index** (execute `index_accounts`) - produces account_index
5. **Load dictionary** (execute `load_dictionary`) - produces dictionary_attached
6. **Map source rows** (execute `map_lines`) - requires account_index and dictionary_attached
7. **Publish results** (execute `publish`) - confirms mapped_rows in available_outputs

## Cautions
- Ensure all group expansions (account, store) are completed before mapping
- Verify dictionary_attached is available before map_lines execution
- Monitor remaining calls (7 available) and work units (5 available)
- Do not reuse expanded groups or account_index after they are consumed
- Failure to complete prerequisites voids the candidate

Current observations and environment feedback always override this skill.