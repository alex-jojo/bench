# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` for reporting-line detail by loading the account dictionary, expanding necessary groups, and mapping source postings to reporting lines.

## Possible Strategies
1. Load the account dictionary to enable mapping via `load_dictionary`.
2. Expand the period group to unlock source rows using `expand_period`.
3. Apply `map_lines` to assign reporting lines to original postings.
4. Publish the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **load-dictionary prerequisite**: Dictionary attachment is mandatory before mapping (from `dependency-r12-r06`, `dependency-r12-r10`, `dependency-r12-r17`).
- **group expansion**: Period expansion is required to unlock source rows (from `dependency-r12-r05`, `dependency-r12-r08`).
- **direct mapping**: `map_lines` produces `mapped_rows` directly if `dictionary_attached` and `source_rows` are present (from `dependency-r12-r17`).

## Execution Checklist
1. **Check dictionary status**:  
   - If `dictionary_attached` is not in `available_outputs`, call `load_dictionary`.  
   - Verify `dictionary_attached` appears in `available_outputs` via `inspect`.

2. **Expand period group**:  
   - Call `expand_period` to unlock `source_rows`.  
   - Confirm `source_rows` is available via `inspect`.

3. **Map lines**:  
   - Call `map_lines` to assign reporting lines to source accounts.  
   - Ensure `mapped_rows` is generated and confirmed via `inspect`.

4. **Publish deliverable**:  
   - Call `publish` only after `mapped_rows` is validated.  
   - Confirm publication success via `publication_accepted`.

## Cautions
- **Prerequisite dependency**: Skipping `load_dictionary` or group expansion voids the candidate irreversibly.  
- **Resource limits**: Use `inspect` to monitor `work_units` and `remaining_calls` to avoid exceeding limits.  
- **No shortcuts**: Avoid alternative paths with pre-exposed grouping keys (e.g., `store_expanded`) unless confirmed via `inspect`.  
- **Validation**: Always verify `mapped_rows` exists before publication to prevent failed submissions.

Current observations and environment feedback always override this skill.