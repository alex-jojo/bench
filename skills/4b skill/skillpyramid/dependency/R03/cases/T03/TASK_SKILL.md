# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to each source account to generate the required output `mapped_rows`, leveraging the base worksheet and necessary tools.

## Possible Strategies
1. Expand the store group to access `source_rows` from the base worksheet.
2. Attach the account dictionary using `load_dictionary` to enable mapping.
3. Apply `map_lines` to assign reporting lines after ensuring all prerequisites are met.
4. Publish the worksheet once `mapped_rows` is generated.

## Retrieved Lessons
- **workflow-driven-worksheet-preparation**: Sequential tool application (expand_store → map_lines) is critical for output generation.
- **dependency-r03-r10**: `expand_account`, `index_accounts`, and `expand_period` are prerequisites for `map_lines`, but `expand_store` is sufficient for this task.
- **dependency-r03-r08**: Expanding store, account, and period groups is necessary to generate required outputs for publication.

## Execution Checklist
1. **Check for `source_rows`**: If missing, expand the store group (`expand_store`) to access it from the base worksheet.
2. **Check for `dictionary_attached`**: If missing, call `load_dictionary` to attach the account dictionary.
3. **Apply `map_lines`**: Once `source_rows` and `dictionary_attached` are present, use `map_lines` to generate `mapped_rows`.
4. **Publish**: Submit the worksheet using `publish` when `mapped_rows` is confirmed as the required output.

## Cautions
- **Missing `source_rows`**: Attempting `map_lines` without `source_rows` will void the candidate.
- **Missing `dictionary_attached`**: `map_lines` requires the dictionary to be attached for proper mapping.
- **Single-use processing**: Reapplying tools already performed will void the candidate. Ensure tools are used in the correct order.
- **Publication criteria**: Only publish when `mapped_rows` is present and all required outputs are materialized.

Current observations and environment feedback always override this skill.