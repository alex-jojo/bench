# Source Posting Register

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate source postings with period, store, source account, and signed amount by expanding required groups, loading the dictionary, and mapping lines.

## Possible Strategies
1. Load the account dictionary to enable field mapping.
2. Expand the period group to unlock source rows.
3. Map original postings to structured format using the dictionary.
4. Verify mapped_rows contains required fields before publication.

## Retrieved Lessons
- **expand-group**: Expand period group to unlock source rows (expand_period).
- **dependency-r04-r05**: Load dictionary and expand period for mapping workflow.
- **dependency-r04-r02**: Use account expansion strategy if needed, but prioritize period expansion here.

## Execution Checklist
1. **Load Dictionary**: Use `load_dictionary` to attach the account dictionary.  
   - Check: `dictionary_attached` in `available_outputs`  
2. **Expand Period**: Apply `expand_period` to unlock source rows.  
   - Check: `period_expanded` in `available_outputs`  
3. **Map Lines**: Use `map_lines` on unlocked source rows with dictionary.  
   - Check: `mapped_rows` in `available_outputs` and contains period, store, source account, signed amount  
4. **Publish**: Submit worksheet if all required fields are present in `mapped_rows`.

## Cautions
- Ensure dictionary loading precedes mapping to avoid missing account mappings.  
- Verify `mapped_rows` includes all required fields (period, store, source account, signed amount) before publication.  
- Do not apply redundant expansions (e.g., expand_account) if period expansion already satisfies the deliverable.  
- Monitor remaining calls and work units to avoid exceeding limits.  

Current observations and environment feedback always override this skill.