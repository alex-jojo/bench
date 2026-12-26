# Source Posting Extraction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Extract original postings with period, store, source account, and signed amount from the base worksheet to fulfill the required output of `source_rows`.

## Possible Strategies
1. Expand necessary groups (account, period, store) to unlock required data fields.
2. Load the account dictionary to enable mapping of source accounts.
3. Map lines to structure original postings with the required fields.
4. Publish the structured data once `source_rows` is ready.

## Retrieved Lessons
- **Period Expansion Precedence** (dependency-r12-r18): Ensure `expand_period` is executed before `publish` to meet deliverable requirements.
- **Account Index Generation** (dependency-r12-r09): Expand `period` first to unlock data for `index_accounts`.
- **Direct Expansion and Publication** (dependency-r12-r01): Confirm `expand_account` produces `account_expanded` directly if no further processing is needed.
- **Dictionary Loading** (dependency-r12-r17): Load the dictionary before `map_lines` to assign reporting lines correctly.

## Execution Checklist
1. **Expand Period Group**: Use `expand_period` to generate `period_expanded` (1 call, 1 work unit).  
   - *Check*: `period_expanded` must be in `available_outputs` before proceeding.  
2. **Load Dictionary**: Apply `load_dictionary` to attach the account dictionary (1 call, 1 work unit).  
   - *Check*: `dictionary_attached` must be confirmed via `inspect` before mapping.  
3. **Map Lines**: Use `map_lines` to assign reporting lines to original postings (1 call, 1 work unit).  
   - *Check*: `mapped_rows` must replace `source_rows` in `available_outputs`.  
4. **Publish**: Submit the worksheet with `source_rows` once structured (1 call, 0 work units).  
   - *Check*: Ensure `source_rows` contains period, store, source account, and signed amount fields.  

## Cautions
- **Work Unit Limit**: Only 3 work units are available; avoid redundant steps like unnecessary expansions.  
- **Order Dependency**: `expand_period` must precede `map_lines` to ensure data accessibility.  
- **Prerequisite Checks**: Use `inspect` to verify outputs like `dictionary_attached` before mapping.  
- **No Redundant Operations**: Avoid applying tools already performed by the supplier or during this order.  

Current observations and environment feedback always override this skill.