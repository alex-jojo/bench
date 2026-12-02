# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by attaching the account dictionary, indexing source accounts, expanding the account group, and mapping reporting lines to original postings. This workflow avoids unnecessary period/store expansions when the deliverable does not require them.

## Possible Strategies
1. Load the account dictionary (`load_dictionary`) if not already attached.
2. Index source accounts (`index_accounts`) to create `account_index`.
3. Expand the account group (`expand_account`) to unlock detailed account data.
4. Map reporting lines to original postings using `map_lines` to produce `mapped_rows`.
5. Publish the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` must precede `index_accounts` to establish the account mapping framework.
- **Indexing Requirement**: `index_accounts` is mandatory to generate `account_index`, which is a prerequisite for `map_lines`.
- **Direct Expansion**: Use `expand_account` to generate `account_expanded` when period/store expansions are not needed.
- **Irreversible Steps**: Missing prerequisites (e.g., unattached dictionary) will void the candidate.

## Execution Checklist
- **Check Dictionary**: If `dictionary_attached` is missing, call `load_dictionary` (costs 1 call, 1 work unit).  
- **Index Accounts**: Execute `index_accounts` (costs 1 call, 1 work unit) to produce `account_index`.  
- **Expand Account**: Call `expand_account` (costs 1 call, 1 work unit) to generate `account_expanded`.  
- **Map Lines**: Use `map_lines` (costs 1 call, 1 work unit) to create `mapped_rows`.  
- **Publish**: Finalize with `publish` (costs 1 call, 0 work units) once `mapped_rows` is confirmed.  

## Cautions
- **Prerequisite Dependency**: Fails if `dictionary_attached` or `source_rows` are missing.  
- **Work Unit Limit**: Requires 4 work units (index_accounts, expand_account, map_lines, and publish).  
- **No Redundant Expansions**: Skips `expand_period`/`expand_store` to avoid unnecessary steps.  
- **Immediate Publication**: Delaying `publish` after `mapped_rows` may exhaust work units or void the candidate.  

Current observations and environment feedback always override this skill.