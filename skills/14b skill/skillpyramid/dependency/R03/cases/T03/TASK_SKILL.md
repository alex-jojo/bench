# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping to deliver `mapped_rows` by assigning reporting lines to original postings, ensuring prerequisites like `source_rows` and `account_index` are available.

## Possible Strategies
1. Confirm `source_rows` availability via `expand_period` if missing.
2. Ensure `account_index` exists via `index_accounts` and `expand_account` if needed.
3. Apply `map_lines` to generate `mapped_rows`.
4. Verify deliverable completeness and publish.

## Retrieved Lessons
- **dependency-r03-r10**: `expand_account` and `index_accounts` establish account linkage required for mapping; `expand_period` unlocks `source_rows`.
- **dependency-r03-r05**: `index_accounts` generates `account_index` (prerequisite for mapping), `expand_period` unlocks `source_rows`, and `map_lines` produces `mapped_rows`.
- **data-preparation-mapping-workflow**: Sequential execution of expansions, indexing, and mapping is required; avoid redundant operations like double-expansions or out-of-order tool use.

## Execution Checklist
1. **Check available outputs**: Use `inspect` to confirm presence of `source_rows` and `account_index`.
2. **Unlock `source_rows`**: If missing, apply `expand_period` (no need for `expand_store` or `expand_account` unless required by other dependencies).
3. **Ensure `account_index`**: If missing, first apply `expand_account` (if needed) then `index_accounts`.
4. **Map lines**: Apply `map_lines` to assign reporting lines, producing `mapped_rows`.
5. **Verify deliverable**: Confirm `mapped_rows` exists in `available_outputs` and all prerequisites are satisfied.
6. **Publish**: Use `publish` once `mapped_rows` is available and deliverable requirements are met.

## Cautions
- Never apply `map_lines` without `source_rows` or `account_index` (will void the candidate).
- Avoid redundant expansions (e.g., multiple `expand_period` calls waste work units).
- Monitor work units: `map_lines` and expansions consume 1 unit each; ensure sufficient resources remain for publication.
- If `dictionary_attached` is required for `index_accounts`, ensure it is present in `starting_stock` or attach it via `load_dictionary` before indexing.

Current observations and environment feedback always override this skill.