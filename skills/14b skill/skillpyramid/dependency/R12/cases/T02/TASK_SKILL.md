# Dictionary Handoff Procedure

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-handoff: Ensure the worksheet contains the required account dictionary attachment (dictionary_attached) for batch processing.

## Possible Strategies
Directly apply the load_dictionary tool since the base_worksheet is already present and no prerequisites are required for dictionary attachment. This follows the pattern established in dependency-r12-r04.

## Retrieved Lessons
- **dependency-r12-r04**: Confirms that when the deliverable is dictionary_attached and base_worksheet is in starting_stock, load_dictionary alone suffices. No group expansions or prior indexing operations are required in this context.
- **group-expansion-for-output-unlocking**: Provides general context for output dependency management, though not directly applicable here as dictionary attachment does not require group expansion.

## Execution Checklist
1. Verify base_worksheet is present in starting_stock (confirmed by initial observation).
2. Execute load_dictionary to produce dictionary_attached (available in action_space).
3. Confirm dictionary_attached is present in available_outputs (post-execution verification).

## Cautions
- Do not apply expand_account, expand_period, or index_accounts unless explicitly required by the deliverable (not needed here).
- Ensure the account dictionary is actually supplied in the environment context (assumed per task instruction).
- Avoid redundant processing if dictionary_attached is already present in starting_stock (not the case here).

Current observations and environment feedback always override this skill.