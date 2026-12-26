# Reporting Line Assignment for Source Accounts

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to generate `mapped_rows` by assigning reporting lines to source accounts, leveraging account expansions and indexing.

## Possible Strategies
1. Load the account dictionary if missing.
2. Index accounts to create `account_index`.
3. Expand store groups to unlock `source_rows`.
4. Map lines to produce `mapped_rows`.
5. Publish when deliverable is complete.

## Retrieved Lessons
- **dependency-r07-r06** confirms `load_dictionary` and `index_accounts` must precede `map_lines`.
- **dependency-r07-r10** emphasizes account and store expansions as prerequisites for mapping.
- **dependency-r07-r12** warns that `index_accounts` requires `dictionary_attached` to avoid voiding operations.

## Execution Checklist
1. **Check for dictionary**: If `dictionary_attached` is missing, use `load_dictionary` (1 work unit).
2. **Index accounts**: Apply `index_accounts` to generate `account_index` (1 work unit).
3. **Expand store**: Use `expand_store` to unlock `source_rows` (1 work unit).
4. **Map lines**: Execute `map_lines` to produce `mapped_rows` (1 work unit).
5. **Publish**: Submit via `publish` when `mapped_rows` is confirmed (0 work units).

## Cautions
- Avoid redundant expansions (e.g., `expand_account` is already in starting_stock).
- Ensure `dictionary_attached` is present before indexing.
- Monitor work units: 4 total available, 1 consumed per step (steps 1–4).
- If `source_rows` remains missing after `expand_store`, consider alternative expansions.

Current observations and environment feedback always override this skill.