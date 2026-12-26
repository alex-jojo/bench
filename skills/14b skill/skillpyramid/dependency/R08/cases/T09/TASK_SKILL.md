# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data preparation to deliver source_rows containing original postings with period, store, source account, and signed amount details.

## Possible Strategies
1. Expand period, account, and store groups to expose source_rows directly (as observed in dependency-r08-r08).
2. If source_rows are not available, load the account dictionary and map lines (as in dependency-r08-r10).

## Retrieved Lessons
- **dependency-r08-r08**: Expanding period, account, and store groups directly enables source_rows creation without needing map_lines or aggregate.
- **dependency-r08-r10**: If source_rows are not available, the sequence expand-account → load-dictionary → expand-store → map-lines → publish achieves the target with optimal call efficiency.
- **data-preparation-workflow**: Validate deliverables via publication only when required output is explicitly present in available_outputs.

## Execution Checklist
1. **Expand Groups**: Use `expand_period`, `expand_account`, and `expand_store` to unlock source_rows. 
   - Check if `source_rows` appears in available_outputs after expansion.
   - This sequence uses 3 work units and 3 calls.
2. **Verify Source Rows**: If `source_rows` is available, proceed to `publish` immediately.
3. **Alternative Path (if needed)**: 
   - If `source_rows` is still missing, execute:
     - `load_dictionary` (requires dictionary_attached)
     - `expand_store` (to expose source_rows)
     - `map_lines` (requires source_rows and dictionary_attached)
     - Confirm `mapped_rows` is available before `publish`.
4. **Publish**: Only when required output (`source_rows` or `mapped_rows`) is explicitly present in available_outputs.

## Cautions
- Processing steps are single-use and irreversible. Avoid redundant expansions or mappings.
- Work units are limited (3 available). Expanding all three groups consumes all work units, leaving no room for additional steps.
- Publication requires exact match of `required_output` in available_outputs. Do not publish if deliverable is incomplete.
- If `source_rows` is not available after group expansions, consider if the supplier's base worksheet is incomplete or if additional prerequisites (like dictionary_attached) are missing.

Current observations and environment feedback always override this skill.