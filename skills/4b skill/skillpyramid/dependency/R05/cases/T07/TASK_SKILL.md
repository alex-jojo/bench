# Reporting-line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts using the account dictionary and available worksheet data, ensuring the output meets the required format.

## Possible Strategies
1. **Load the account dictionary** to establish mappings between accounts and supplier records.
2. **Expand the store group** to access source rows for mapping.
3. **Apply the mapping** tool to assign reporting lines to source accounts.
4. **Publish** the worksheet once the required output (`mapped_rows`) is generated.

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` must be called first to link accounts to supplier records (dependency-r05-r05).
- **Store Expansion**: `expand_store` is required to access source rows for mapping (dependency-r05-r05).
- **Sequential Processing**: `map_lines` depends on both `dictionary_attached` and `store_expanded` being available (dependency-r05-r05).
- **Publication Workflow**: Follow the group expansion and publication pattern (group-expansion-and-publication-pattern).

## Execution Checklist
1. **Check for dictionary attachment**: If `dictionary_attached` is not present, call `load_dictionary`.
2. **Check for store expansion**: If `store_expanded` is not present, call `expand_store`.
3. **Map lines**: Call `map_lines` to assign reporting lines to source accounts.
4. **Publish**: Call `publish` once `mapped_rows` is generated and the worksheet meets the deliverable.

## Cautions
- Ensure `load_dictionary` is called before `map_lines` to avoid missing prerequisites.
- Avoid redundant expansions (e.g., `expand_account` or `expand_period`) if not required.
- Verify `store_expanded` is available before applying `map_lines`.
- Current observations and environment feedback always override this skill.