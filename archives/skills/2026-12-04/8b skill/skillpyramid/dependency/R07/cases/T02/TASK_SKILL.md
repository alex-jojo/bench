# Attach Dictionary for Batch

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet when it is missing from the initial batch configuration, ensuring prerequisite group expansions and indexing are completed.

## Possible Strategies
1. Verify the presence of `dictionary_attached` in `available_outputs` using `inspect`
2. If missing, execute prerequisite group expansions (`expand_period`, `expand_account`, `expand_store`) and `index_accounts` via `group-expansion-indexing-prerequisites`
3. Apply `load_dictionary` to attach the dictionary
4. Publish the completed worksheet with `dictionary_attached` as the deliverable

## Retrieved Lessons
- **dependency-r07-r09**: Requires prerequisite group expansions and indexing before dictionary attachment
- **group-expansion-indexing-prerequisites**: Provides foundational operations for period, account, and store expansions along with account indexing
- **dependency-r07-r12**: Ensures dictionary loading occurs after prerequisite expansions

## Execution Checklist
- [ ] Use `inspect` to confirm `dictionary_attached` is not already in `available_outputs`
- [ ] If missing, verify `period_expanded`, `account_expanded`, `store_expanded`, and `account_index` are present
  - [ ] If any are missing, execute `group-expansion-indexing-prerequisites` to create them
- [ ] Apply `load_dictionary` to produce `dictionary_attached`
- [ ] Use `publish` to submit the worksheet with `dictionary_attached` as the deliverable

## Cautions
- Assumes the account dictionary file is available in the base worksheet
- Requires prerequisite group expansions and indexing if they are not already present
- Failure to complete prerequisite steps voids the candidate
- Use `inspect` before and after operations to verify output states
- Limited to 4 calls and 2 work units; optimize steps to avoid resource exhaustion

Current observations and environment feedback always override this skill.