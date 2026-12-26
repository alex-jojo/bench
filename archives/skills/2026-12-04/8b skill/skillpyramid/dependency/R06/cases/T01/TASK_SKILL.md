# Generate Account Index for Supplier Record Key Linkage

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `account_index` output by applying the `index_accounts` tool directly to the base worksheet, then publish the completed worksheet to satisfy the deliverable.

## Possible Strategies
1. Confirm the `base_worksheet` is available in `starting_stock`.
2. Apply the `index_accounts` tool to produce the required `account_index` output.
3. Verify `account_index` appears in `available_outputs`.
4. Publish the worksheet once the deliverable is satisfied.

## Retrieved Lessons
- **dependency-r06-r19**: The `index_accounts` tool is mandatory to produce `account_index` before publication. Redundant steps (e.g., re-expanding groups) void the candidate.
- **dependency-r06-r04**: Direct use of `index_accounts` generates `account_index` without requiring intermediate expansions or mappings, as confirmed by trajectory R04.

## Execution Checklist
1. **Confirm base_worksheet availability**: Use `inspect` to verify `base_worksheet` is in `available_outputs`.  
2. **Apply index_accounts**: Execute `index_accounts` to generate `account_index`.  
   - Consumes 1 call and 1 work unit.  
3. **Verify output**: Check `available_outputs` includes `account_index` via `inspect`.  
4. **Publish**: Use `publish` to submit the worksheet once `account_index` is confirmed.  
   - Consumes 1 call.  

## Cautions
- **Single-use processing**: Do not reapply `index_accounts` if `account_index` already exists in `available_outputs`.  
- **Resource limits**: Ensure remaining calls (≥2) and work units (≥1) are sufficient for `index_accounts` and `publish`.  
- **Prerequisites**: The `base_worksheet` must be present; if missing, this skill cannot proceed.  

Current observations and environment feedback always override this skill.