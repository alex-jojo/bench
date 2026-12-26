# Map Lines for Reporting Detail

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-processing task to deliver original postings with reporting lines assigned to each source account via mapped_rows output.

## Possible Strategies
1. Expand period group to unlock source_rows (required for mapping)
2. Load account dictionary to enable reporting line assignment
3. Apply map_lines to source_rows using dictionary mappings
4. Verify mapped_rows output and publish

## Retrieved Lessons
- Group expansion (expand_period) is required to unlock source_rows when store is already expanded
- Dictionary attachment (load_dictionary) is a prerequisite for mapping operations
- Map_lines directly produces required output when source data and dictionary are available

## Execution Checklist
1. [Check] Confirm store_expanded is available in starting_stock
2. [Expand] Apply expand_period to unlock source_rows (if missing)
3. [Load] Execute load_dictionary to attach account mappings
4. [Map] Apply map_lines to assign reporting lines to source_rows
5. [Verify] Confirm mapped_rows appears in available_outputs
6. [Publish] Submit via publish when deliverable is complete

## Cautions
- Avoid redundant expansions (already expanded store)
- Ensure dictionary is loaded before mapping
- Respect work unit limits (3 units used in optimal path)
- Do not apply aggregate or index operations for this deliverable
- Verify source_rows availability before mapping

Current observations and environment feedback always override this skill.