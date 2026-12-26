# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver source postings with period, store, source account, and signed amount by expanding necessary groups and publishing when source_rows are available.

## Possible Strategies
Expand the store group to unlock source_rows, then verify availability and publish. This follows the dependency chain from trajectory R09, where expanding the store group enabled source_rows to be available for publication.

## Retrieved Lessons
- **Expand Store First**: Expand the store group before indexing accounts when source_rows are unavailable (from dependency-r08-r09).
- **Group Expansion Order**: Expand groups in sequence (period → account → store) to unlock source_rows (from dependency-r08-r08).
- **Prerequisite Checks**: Ensure the store group is the outermost remaining group to avoid voiding the candidate (from expand-group).

## Execution Checklist
1. **Expand Store Group**: Use `expand_store` to open the store group (costs 1 call, 1 work unit).  
   - Verify the store group is the outermost remaining group.  
   - Confirm `store_expanded` is not already in `available_outputs`.  

2. **Inspect Worksheet**: Use `inspect` to check if `source_rows` are now available.  
   - If `source_rows` are present, proceed to publish.  
   - If not, re-evaluate group expansion order or prerequisites.  

3. **Publish Deliverable**: Use `publish` once `source_rows` are confirmed available (costs 1 call, 0 work units).  
   - Ensure no irreversible failures occurred during expansion.  

## Cautions
- **Resource Limits**: Only 5 calls and 3 work units are available. Avoid redundant operations.  
- **Group Order**: Expanding non-outermost groups voids the candidate. Always verify the store group is the outermost.  
- **Prerequisite Dependency**: If `source_rows` are not available after expanding the store group, consider expanding period and account groups sequentially (as in dependency-r08-r08).  
- **No Redundancy**: This skill assumes `source_rows` are unlocked by store expansion. If not, additional steps may be required.  

Current observations and environment feedback always override this skill.