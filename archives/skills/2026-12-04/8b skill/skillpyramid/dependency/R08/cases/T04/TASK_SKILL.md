# Deliver Store Totals

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `store_totals` by expanding the store group, mapping reporting lines, aggregating data, and publishing the final totals. This workflow ensures all prerequisites are met for publication.

## Possible Strategies
1. Expand the store group to unlock source data
2. Load the account dictionary for mapping
3. Map original postings to reporting lines
4. Aggregate mapped data into store totals
5. Publish the final signed totals

## Retrieved Lessons
- **Group Expansion First**: Store expansion must occur before mapping (dependency-r08-r09)
- **Dictionary Dependency**: Account dictionary must be attached before mapping (dependency-r08-r07)
- **Outermost Group Check**: Store group must be outermost remaining for expansion (expand-group)
- **Prerequisite Order**: Expansion → Dictionary → Mapping → Aggregation → Publication (dependency-r08-r20)

## Execution Checklist
- [ ] Confirm `store_expanded` is missing from `available_outputs`  
- [ ] Execute `expand_store` to unlock source data  
- [ ] Verify `store_expanded` appears in `available_outputs`  
- [ ] Execute `load_dictionary` to attach account dictionary  
- [ ] Execute `map_lines` to assign reporting lines  
- [ ] Verify `mapped_rows` appears in `available_outputs`  
- [ ] Execute `aggregate` to produce `store_totals`  
- [ ] Confirm `store_totals` is available and meets target requirements  
- [ ] Execute `publish` to submit final deliverable  

## Cautions
- **Outermost Group Requirement**: Expanding non-outermost groups voids the candidate. Always verify store group is outermost.  
- **Prerequisite Check**: This skill assumes `store_expanded` is missing. If already present, skip expansion.  
- **Resource Limits**: Monitor remaining calls (9) and work units (7) to avoid exceeding limits.  
- **Dictionary Dependency**: Failure to load dictionary before mapping causes irreversible failure.  
- **Aggregation Requirements**: Ensure `mapped_rows` is available before attempting aggregation.  

Current observations and environment feedback always override this skill.