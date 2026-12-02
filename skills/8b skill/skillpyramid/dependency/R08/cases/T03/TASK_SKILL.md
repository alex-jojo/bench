# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to original postings to produce `mapped_rows`, fulfilling the target deliverable of reporting-line detail.

## Possible Strategies
1. Expand the account group to unlock `source_rows` via `expand_account`.
2. Load the account dictionary to link source accounts to reporting lines using `load_dictionary`.
3. Map lines to original postings using `map_lines` once `source_rows` are available.
4. Publish the worksheet containing `mapped_rows` once all prerequisites are satisfied.

## Retrieved Lessons
- **Group Expansion**: Expand the account group first to generate `source_rows` (dependency-r08-r15). 
- **Dictionary Attachment**: Load the account dictionary to enable mapping (dependency-r08-r20). 
- **Outermost Group Check**: Always verify the group is the outermost remaining before expansion (dependency-r08-r02). 

## Execution Checklist
1. **Inspect Worksheet**: Use `inspect` to confirm `source_rows` are missing from `available_outputs`.  
2. **Expand Account Group**: Execute `expand_account` to generate `account_expanded` and unlock `source_rows`.  
   - Verify `account_expanded` appears in `available_outputs` after expansion.  
3. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary, producing `dictionary_attached`.  
4. **Map Lines**: Run `map_lines` to assign reporting lines to original postings, generating `mapped_rows`.  
   - Ensure `mapped_rows` is created without voiding the candidate.  
5. **Publish**: Submit the worksheet for delivery using `publish` once `mapped_rows` is complete.  

## Cautions
- **Group Expansion**: Expanding a non-outermost group voids the candidate. Always confirm the account group is the outermost remaining.  
- **Prerequisite Order**: Dictionary must be loaded before mapping.  
- **Resource Limits**: Use `inspect` to monitor remaining calls and work units to avoid irreversible failures.  
- **No Redundancy**: This skill assumes `source_rows` are unlocked via account expansion; alternative paths (e.g., store expansion) are not tested here.  

Current observations and environment feedback always override this skill.