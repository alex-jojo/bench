# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet data to deliver original postings with reporting lines assigned to each source account, producing the required mapped_rows output.

## Possible Strategies
1. Expand the account group to unlock source data
2. Load the account dictionary for reference
3. Index accounts to enable mapping
4. Map original postings to reporting lines
5. Verify mapped_rows meets deliverable requirements

## Retrieved Lessons
- From group-expansion-for-key-materialization: Expanding the account group is required to materialize account_expanded and unlock source_rows
- From dependency-r09-r06: The sequence index_accounts → load_dictionary → map_lines is necessary for reporting-line mapping
- From dependency-r09-r08: Expanding the account group is a prerequisite for source_rows availability

## Execution Checklist
1. Check if account_expanded is available in starting_stock. If not:
   - Apply expand_account to materialize account_expanded
2. Apply index_accounts to build the account index (prerequisite for mapping)
3. Apply load_dictionary to attach the account dictionary (prerequisite for mapping)
4. Apply map_lines to assign reporting lines to original postings
5. Verify mapped_rows is available in available_outputs
6. Apply publish to submit the completed worksheet

## Cautions
- Avoid redundant expansions that consume work units without value
- Verify prerequisite outputs (account_expanded, account_index, dictionary_attached) before attempting mapping
- Publishing must only occur after mapped_rows is fully realized
- Do not apply operations that have already been performed by the supplier or during this order

Current observations and environment feedback always override this skill.