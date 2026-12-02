# Mapped Rows from Index and Dictionary

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by expanding the account group and applying mapping using pre-existing `account_index` and `dictionary_attached`, while preserving the year-end adjustment batch's separate entries.

## Possible Strategies
1. Expand the account group to unlock detailed account data (`account_expanded`) if not already available.
2. Use `map_lines` to assign reporting lines to original postings, leveraging the pre-existing `account_index` and `dictionary_attached`.
3. Publish the worksheet once `mapped_rows` is confirmed.

## Retrieved Lessons
- **dependency-r02-r05**: Prioritize account expansion (`expand_account`) before mapping to ensure data accessibility.
- **expand-group-to-expanded-output**: Use single-group expansion for account data without period/store overhead.
- **dependency-r02-r17**: Confirm `account_index` and `dictionary_attached` are available before invoking `map_lines`.

## Execution Checklist
1. **Check Account Expansion**:  
   - If `account_expanded` is missing, call `expand_account` to generate it.  
   - Verify `account_expanded` is added to available_outputs.  

2. **Map Lines**:  
   - Execute `map_lines` to assign reporting lines to original postings.  
   - Confirm `mapped_rows` is produced and replaces `source_rows` in available_outputs.  

3. **Publish**:  
   - Call `publish` to submit the worksheet as the deliverable.  
   - Ensure no prerequisites (e.g., missing `dictionary_attached`) void the candidate.  

## Cautions
- **Avoid Redundant Expansions**: Skip `expand_period`/`expand_store` as the deliverable does not require period/store grouping.  
- **Dependency on Dictionary**: If `dictionary_attached` is missing, the candidate is voided (though starting_stock includes it).  
- **Work Unit Limits**: Use 3 work units for expansion and mapping; reserve 0 for publication.  

Current observations and environment feedback always override this skill.