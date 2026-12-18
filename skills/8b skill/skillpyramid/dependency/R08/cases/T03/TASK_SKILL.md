# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by loading the account dictionary, expanding required groups, and mapping original postings to reporting lines, fulfilling the reporting deliverable requirement.

## Possible Strategies
1. Load the account dictionary to enable accurate line mapping.
2. Expand the store group to unlock store-level keys for indexing.
3. Map lines using the expanded store and attached dictionary to produce `mapped_rows`.
4. Validate `mapped_rows` availability before publication.

## Retrieved Lessons
- **Dictionary Attachment**: `load_dictionary` is prerequisite for mapping (from dependency-r08-r17).
- **Group Expansion**: `expand_store` unlocks store keys needed for mapping (from dependency-r08-r05).
- **Single-Use Constraints**: Reusing expansions voids the candidate (from dependency-r08-r06).
- **Work Unit Limits**: 6 work units limit parallel operations (from framework cautions).

## Execution Checklist
1. **Check Prerequisites**: Confirm `base_worksheet` and no prior expansions of store/account groups.  
2. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (produces `dictionary_attached`).  
3. **Expand Store Group**: Use `expand_store` to produce `store_expanded` (opens outermost store group).  
4. **Map Lines**: Use `map_lines` with `store_expanded` and `dictionary_attached` to generate `mapped_rows`.  
5. **Verify Output**: Inspect `available_outputs` to confirm `mapped_rows` is present.  
6. **Publish**: Use `publish` to submit `mapped_rows` when validated.  

## Cautions
- **Missing Dictionary**: Without `dictionary_attached`, mapping fails irreversibly.  
- **Premature Mapping**: Mapping without `store_expanded` voids the candidate.  
- **Work Unit Limits**: 6 work units may restrict parallel operations; prioritize critical steps.  
- **Expansion Reuse**: Reapplying `expand_store` or `expand_account` voids the candidate.  

Current observations and environment feedback always override this skill.