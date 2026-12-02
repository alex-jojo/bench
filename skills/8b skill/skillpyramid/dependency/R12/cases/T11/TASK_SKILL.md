# Source Posting Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows with period, store, source account, and signed amount from a base worksheet and account expansion.

## Possible Strategies
1. Load the account dictionary to enable mapping (load_dictionary).
2. Expand the period group to unlock account indexing (expand_period).
3. Build the account index linking source accounts to records (index_accounts).
4. Expand the store group to include store-level data (expand_store).
5. Map original postings to reporting lines using the dictionary (map_lines).
6. Verify source_rows availability via inspection (inspect).
7. Publish when source_rows are confirmed (publish).

## Retrieved Lessons
- **load_dictionary** is critical for mapping (dependency-r12-r17).
- **expand_period** must precede account indexing (dependency-r12-r09).
- **index_accounts** requires expanded period data (dependency-r12-r09).
- **map_lines** generates mapped_rows, which replaces source_rows (common_instructions).
- **inspect** confirms output availability before publishing (dependency-r12-r18).

## Execution Checklist
1. **Check dictionary attachment**: Use `load_dictionary` if `dictionary_attached` is missing.
2. **Expand period**: Apply `expand_period` to unlock account indexing.
3. **Build account index**: Use `index_accounts` after period expansion.
4. **Expand store**: Apply `expand_store` to include store-level data.
5. **Map lines**: Execute `map_lines` with dictionary attached.
6. **Inspect outputs**: Use `inspect` to confirm `source_rows` availability.
7. **Publish**: Submit worksheet via `publish` when `source_rows` are present.

## Cautions
- **No dictionary**: Skip mapping steps if dictionary is already attached.
- **Missing expansions**: Period/store expansion is required for indexing/mapping.
- **Order dependency**: Period expansion must precede account indexing.
- **Work unit limit**: 2 work units available; avoid unnecessary steps.
- **Prerequisite checks**: Always inspect outputs before publishing.

Current observations and environment feedback always override this skill.