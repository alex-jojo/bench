# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `source_rows` by expanding groups, loading the dictionary, and mapping lines to fulfill the deliverable of one original posting per row with period, store, source account, and signed amount.

## Possible Strategies
1. Load the account dictionary to enable mapping.
2. Expand the period group to unlock source rows.
3. Expand the account group if needed for additional context.
4. Map lines using the dictionary and expanded groups.
5. Verify `source_rows` availability and publish.

## Retrieved Lessons
- **`load_dictionary`**: Attach the account dictionary to enable mapping (from `dependency-r04-r05`).
- **`expand_period`**: Unlock `source_rows` by expanding the period group (from `expand-group`).
- **`map_lines`**: Assign reporting lines to original postings using the dictionary and expanded groups (from `dependency-r04-r10`).

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.  
   - *Check*: Confirm `dictionary_attached` appears in `available_outputs`.  
2. **Expand Period**: Apply `expand_period` to unlock `source_rows`.  
   - *Check*: Verify `period_expanded` is in `available_outputs`.  
3. **Expand Account** (if needed): Apply `expand_account` to unlock account-level details.  
   - *Check*: Confirm `account_expanded` is available.  
4. **Map Lines**: Use `map_lines` with the dictionary and expanded groups.  
   - *Check*: Ensure `mapped_rows` is generated.  
5. **Publish**: Submit the worksheet if `source_rows` are present in `available_outputs`.  
   - *Check*: Confirm `source_rows` exist and work units/calls remain sufficient.  

## Cautions
- **Prerequisite Dependency**: `load_dictionary` must succeed before mapping.  
- **Single-Step Expansion**: Expand groups (e.g., `period_expanded`) in isolation; avoid nested expansions.  
- **Irreversible Failure**: Missing prerequisites (e.g., `dictionary_attached`) void the candidate.  
- **Work Unit Limits**: Ensure sufficient work units (3 available) for expansions and mapping.  

Current observations and environment feedback always override this skill.