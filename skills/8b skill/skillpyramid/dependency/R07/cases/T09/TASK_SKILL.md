# Source Posting Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver original postings with period, store, source account, and signed amount metadata by expanding groups, mapping, and publishing

## Possible Strategies
1. Expand account, period, and store groups to unlock metadata fields
2. Load account dictionary for mapping reference
3. Map source rows to reporting lines using available index
4. Validate output meets delivery requirements
5. Publish final worksheet

## Retrieved Lessons
- Use group expansion operations to unlock metadata fields
- Load dictionary for mapping reference
- Map source rows to reporting lines using account index
- Validate output structure before publication

## Execution Checklist
1. **Expand account group** (`expand_account`) - produces `account_expanded` (1 call)
2. **Expand period group** (`expand_period`) - produces `period_expanded` (1 call)
3. **Expand store group** (`expand_store`) - produces `store_expanded` (1 call)
4. **Load dictionary** (`load_dictionary`) - attaches account dictionary (1 call)
5. **Map lines** (`map_lines`) - assigns reporting lines to source postings (1 call)
6. **Publish** (`publish`) - submits final worksheet (1 call)

## Cautions
- Limited work units (3) require efficient processing
- Ensure all group expansions complete before mapping
- Verify dictionary attachment before mapping operations
- Watch for missing prerequisites that could void the candidate
- Remaining calls: 5 (after 5 operations, 0 calls left)

Current observations and environment feedback always override this skill.