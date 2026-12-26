# Reporting Line Assignment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver `mapped_rows` by assigning reporting lines to source accounts.

## Possible Strategies
Generate account index, expand account groups, map original postings to reporting lines, then publish results.

## Retrieved Lessons
- **dependency-r10-r05**: Confirmed optimal sequence of account index generation → account expansion → line mapping → publication.
- **index-accounts-for-account-index**: Requires `source_rows` and `dictionary_attached` before indexing.
- **dependency-r10-r10**: Validated that `load_dictionary` is required when `dictionary_attached` is missing from starting stock.

## Execution Checklist
1. Check if `dictionary_attached` exists in available outputs:
   - If missing, apply `load_dictionary` (costs 1 call, 0 work units).
2. Apply `expand_account` to generate `account_expanded` and unlock `source_rows` (costs 1 call, 1 work unit).
3. Apply `index_accounts` to produce `account_index` using `source_rows` and `dictionary_attached` (costs 1 call, 1 work unit).
4. Apply `map_lines` to assign reporting lines to source postings, producing `mapped_rows` (costs 1 call, 1 work unit).
5. Verify `mapped_rows` exists in available outputs.
6. Execute `publish` to submit the worksheet (costs 1 call, 0 work units).

## Cautions
- Avoid reusing `expand_store` or `aggregate` as they produce unrelated outputs.
- Ensure `dictionary_attached` is available before indexing to prevent voiding the candidate.
- Monitor work units: 5 total available, 3 consumed by processing steps.
- Do not attempt to expand nested groups beyond account/period unless explicitly required.

Current observations and environment feedback always override this skill.