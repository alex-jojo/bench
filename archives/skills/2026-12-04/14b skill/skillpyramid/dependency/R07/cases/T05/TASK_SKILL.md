# Reporting Line Assignment for Original Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver original postings with reporting lines assigned to each source account (`mapped_rows`)

## Possible Strategies
1. Ensure dictionary is attached via `load_dictionary` if missing
2. Index accounts to link source accounts to supplier records
3. Expand store groups to expose `source_rows`
4. Map lines to assign reporting lines to postings
5. Publish once `mapped_rows` is available

## Retrieved Lessons
- From dependency-r07-r05: `index_accounts` must precede `map_lines` to ensure account records are indexed for assignment. `expand_store` is required to expose `source_rows` needed for `map_lines`.
- From dependency-r07-r06: `load_dictionary` must be applied before `index_accounts` to attach the account dictionary, which is required for proper account indexing.
- From hierarchical-data-materialization-workflow: Operations are single-use and must be applied in sequence with proper prerequisites.

## Execution Checklist
1. **Verify dictionary availability**: If `dictionary_attached` is missing, call `load_dictionary` to attach the account dictionary (costs 1 call/work unit)
2. **Index accounts**: Apply `index_accounts` to link source accounts to supplier records (requires `dictionary_attached`, costs 1 call/work unit)
3. **Expose source rows**: Call `expand_store` to reveal `source_rows` (costs 1 call/work unit)
4. **Map lines**: Apply `map_lines` to assign reporting lines to postings (requires `source_rows` and `account_index`, costs 1 call/work unit)
5. **Validate output**: Confirm `mapped_rows` exists in available_outputs
6. **Publish**: Submit worksheet via `publish` once deliverable is complete (costs 1 call, but 0 work units)

## Cautions
- Never reuse operations like `index_accounts` or `map_lines` after they've been applied - this voids the candidate
- Ensure `dictionary_attached` is present before calling `index_accounts` (missing dictionary causes irreversible failure)
- Verify `source_rows` availability before calling `map_lines` - `expand_store` may be required if missing
- Monitor remaining work units (max 5) and calls (max 7) to avoid exhausting resources mid-process

Current observations and environment feedback always override this skill.