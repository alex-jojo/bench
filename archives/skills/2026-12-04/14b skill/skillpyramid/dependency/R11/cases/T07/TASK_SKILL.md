# Reporting Line Assignment Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings, fulfilling the deliverable when `mapped_rows` is required and `source_rows` is missing.

## Possible Strategies
1. Reuse `index_accounts` to generate `account_index` if missing
2. Expand period groups to unlock `source_rows`
3. Apply `map_lines` directly to produce `mapped_rows`
4. Publish when deliverable is complete

## Retrieved Lessons
- **dependency-r11-r05** confirms that `expand_period` is required to access `source_rows` for mapping, and that `index_accounts` must be completed before mapping.
- **dependency-r11-r17** emphasizes that `map_lines` must be applied to `source_rows` after `account_index` is available to avoid voids.
- **dependency-r11-r10** validates that expanding store and period groups, combined with reused indexing, enables proper mapping.

## Execution Checklist
1. [Inspect] Confirm availability of `dictionary_attached` in starting_stock
   - If missing, apply `load_dictionary` to attach account dictionary
2. [Reuse] Apply `index_accounts` to generate `account_index` if not already present
3. [Expand] Apply `expand_period` to unlock access to `source_rows`
4. [Map] Apply `map_lines` to assign reporting lines to original postings, generating `mapped_rows`
5. [Publish] Submit worksheet when `mapped_rows` is available in available_outputs

## Cautions
- Do not apply `map_lines` without first completing `index_accounts` and `expand_period`
- Monitor work_units (maximum 4) to avoid exhausting resources during expansion/mapping
- Avoid reprocessing completed operations (e.g., `expand_store` or `aggregate`) to prevent voiding the candidate
- If `dictionary_attached` is missing, load it before proceeding with indexing

Current observations and environment feedback always override this skill.