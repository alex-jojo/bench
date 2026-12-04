# Reporting-Line Assignment for Original Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet data to deliver `mapped_rows` by assigning reporting lines to original postings, ensuring all prerequisites are met.

## Possible Strategies
1. Load the account dictionary to enable indexing.
2. Generate an account index to map source accounts to supplier keys.
3. Expand the period group to unlock access to `source_rows`.
4. Apply mapping logic to assign reporting lines using `map_lines`.
5. Publish when `mapped_rows` is available.

## Retrieved Lessons
- **dependency-r11-r17** confirms `map_lines` must be applied after `account_index` is generated and `source_rows` is accessible.
- **dependency-r11-r05** shows expanding the period group (`expand_period`) is necessary to unlock `source_rows`.
- **dependency-r11-r10** validates the sequence: load dictionary → index accounts → expand store/period → map lines → publish.

## Execution Checklist
1. **Verify dictionary availability**: If `dictionary_attached` is missing, apply `load_dictionary`.
2. **Generate account index**: Use `index_accounts` to produce `account_index` (prerequisite for mapping).
3. **Unlock source data**: Apply `expand_period` to generate `source_rows` (required for `map_lines`).
4. **Assign reporting lines**: Execute `map_lines` to produce `mapped_rows` (required deliverable).
5. **Finalize**: Use `publish` when `mapped_rows` is available and work units are sufficient.

## Cautions
- Avoid redundant expansions (e.g., `account_expanded` is already present in starting_stock).
- Ensure `dictionary_attached` is loaded before indexing accounts.
- Do not apply `map_lines` without both `source_rows` and `account_index`.
- Monitor work units: this sequence uses 4 units (load, index, expand, map), leaving 1 unit buffer.

Current observations and environment feedback always override this skill.