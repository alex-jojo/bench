# Reporting-Line Mapping with Period Expansion and Dictionary Load

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts by loading the account dictionary, expanding the period group to unlock source rows, and mapping postings to generate `mapped_rows` for publication.

## Possible Strategies
1. Load the account dictionary to enable line assignment.
2. Expand the period group to unlock `source_rows` for mapping.
3. Map lines using the dictionary and expanded period data.
4. Publish `mapped_rows` once all prerequisites are satisfied.

## Retrieved Lessons
- **Load dictionary first**: `load_dictionary` is required for `map_lines` to assign reporting lines (from `dependency-r04-r05`).
- **Expand period group**: Unlock `source_rows` by expanding the period group (from `dependency-r04-r05`).
- **Avoid redundant expansions**: Use existing `account_expanded` and `store_expanded` from `starting_stock` (from `dependency-r04-r06`).

## Execution Checklist
- **Check dictionary status**: Use `inspect` to confirm `dictionary_attached` is available. If not, run `load_dictionary`.
- **Expand period group**: Apply `expand_period` to generate `period_expanded`, unlocking `source_rows`.
- **Verify source rows**: Confirm `source_rows` is accessible after period expansion.
- **Map lines**: Execute `map_lines` to assign reporting lines to postings, using the dictionary and expanded period data.
- **Publish**: Submit the worksheet via `publish` once `mapped_rows` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite dependency**: Missing `dictionary_attached` or unexpanded period voids the workflow.
- **Single-step expansions**: Period expansion must be atomic and cannot be combined with other steps.
- **No redundant expansions**: Avoid re-expanding `account_expanded` or `store_expanded` if already in `starting_stock`.

Current observations and environment feedback always override this skill.