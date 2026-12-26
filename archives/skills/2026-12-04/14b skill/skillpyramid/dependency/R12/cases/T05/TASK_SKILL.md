# Reporting Line Assignment for Original Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet data to deliver original postings with reporting lines assigned to each source account (`mapped_rows`) by unlocking prerequisites through group expansion and mapping.

## Possible Strategies
1. Load the account dictionary to enable reporting line assignments.
2. Expand store and period groups to unlock `source_rows`.
3. Apply `map_lines` to assign reporting lines to original postings.
4. Publish when `mapped_rows` is achieved.

## Retrieved Lessons
- **group-expansion-for-output-unlocking**: Expanding store/period groups unlocks `source_rows`, a prerequisite for `map_lines`.
- **dependency-r12-r05**: `load_dictionary` must precede `map_lines` to ensure reporting line assignments are valid.
- **dependency-r12-r10**: Expanding store and period groups in sequence enables `source_rows` availability.
- **dependency-r12-r20**: Avoid applying `map_lines` when `source_rows` is the deliverable, as it replaces the output.

## Execution Checklist
1. **Check for dictionary attachment**: If `dictionary_attached` is missing, apply `load_dictionary` to ensure reporting line data is accessible.
2. **Unlock source_rows**:
   - Apply `expand_store` to open the store group.
   - Apply `expand_period` to open the period group.
   - Confirm `source_rows` is now available in `available_outputs`.
3. **Assign reporting lines**:
   - Apply `map_lines` to `source_rows` using the loaded dictionary.
   - Verify `mapped_rows` is produced as output.
4. **Finalize**:
   - Use `publish` to submit the worksheet when `mapped_rows` is present and no further processing is needed.

## Cautions
- **Redundant expansions**: Avoid re-expanding groups that have already produced their outputs (e.g., `account_expanded` from `starting_stock`).
- **Work unit constraints**: Ensure at least 4 work units are available (1 for each of `load_dictionary`, `expand_store`, `expand_period`, and `map_lines`).
- **Output validation**: Confirm `source_rows` exists before applying `map_lines` to prevent voiding the candidate.
- **Publication timing**: Only publish after `mapped_rows` is confirmed, as premature mapping or aggregation may invalidate the deliverable.

Current observations and environment feedback always override this skill.