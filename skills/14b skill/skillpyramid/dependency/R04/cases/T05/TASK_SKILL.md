# Reporting Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing task to deliver `mapped_rows` by assigning reporting lines to source accounts, ensuring prerequisites are met with minimal operations.

## Possible Strategies
Follow a dependency-aware sequence: unlock `source_rows` (if missing), attach the account dictionary, then apply `map_lines`. Avoid redundant expansions and ensure prerequisites are satisfied before mapping.

## Retrieved Lessons
- **group-expansion-sequence-for-data-unlocking**: Expansions must follow store → account → period hierarchy if needed, but skip already-present groups.
- **dependency-r04-r05**: `load_dictionary` and `expand_period` may be required to prepare for `map_lines`.
- **dependency-r04-r06**: `index_accounts` and `load_dictionary` are prerequisites for `map_lines` in some cases.
- **dependency-r04-r20**: Avoid overwriting `source_rows` with `map_lines` if the deliverable is `source_rows`, but here `mapped_rows` is the target.

## Execution Checklist
1. **Inspect** the worksheet to confirm `source_rows` is available. If missing:
   - Apply `expand_period` to unlock `source_rows` (as `source_rows` is initially missing but required for mapping).
2. **Load the account dictionary** if `dictionary_attached` is not already present (via `load_dictionary`).
3. **Apply `map_lines`** to assign reporting lines to original postings, producing `mapped_rows`.
4. **Publish** once `mapped_rows` is in `available_outputs`.

## Cautions
- Do not apply `map_lines` without `source_rows` or `dictionary_attached`, as this will void the candidate.
- Avoid expanding `store` or `account` groups unless explicitly required (they are already present in `starting_stock`).
- Ensure `source_rows` is not overwritten by unintended operations like `aggregate`.

Current observations and environment feedback always override this skill.