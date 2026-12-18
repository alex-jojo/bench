# Source Posting Registration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source_rows by expanding store and period groups, loading the account dictionary, and mapping postings to deliver one original posting per row with period, store, source account, and signed amount.

## Possible Strategies
1. Expand store and period groups using direct-group-expansion to expose required dimensions
2. Load the account dictionary to map source accounts to reporting lines
3. Map original postings to reporting lines using the dictionary
4. Validate the worksheet contains all required outputs before publication

## Retrieved Lessons
- Use direct-group-expansion for efficient single-group expansion without unnecessary processing
- Ensure all grouping expansions are completed before mapping operations
- Load dictionary before mapping to establish account-to-line relationships
- Verify outputs match deliverable requirements before finalizing

## Execution Checklist
1. **Expand Store Group**: Use `expand_store` to generate `store_expanded` (1 call)
2. **Expand Period Group**: Use `expand_period` to generate `period_expanded` (1 call)
3. **Load Dictionary**: Attach account dictionary with `load_dictionary` (1 call)
4. **Map Lines**: Assign reporting lines with `map_lines` to create `mapped_rows` (1 call)
5. **Publish**: Submit worksheet with `publish` when `source_rows` is confirmed (1 call)

## Cautions
- Limited work_units (2) require efficient processing: avoid redundant expansions
- Must complete all grouping expansions before mapping operations
- Monitor remaining_calls (4) to optimize step ordering
- Ensure dictionary attachment precedes mapping to maintain data integrity
- Verify `source_rows` contains period, store, source account, and signed amount before final submission

Current observations and environment feedback always override this skill.