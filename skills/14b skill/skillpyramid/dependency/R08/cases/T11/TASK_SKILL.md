# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a source posting register (source_rows) with period, store, source account, and signed amount details from worksheet data.

## Possible Strategies
1. Expand account and store groups to unlock source_rows
2. Verify source_rows availability before publication
3. Use minimal operations to meet deliverable requirements

## Retrieved Lessons
- Expanding period, account, and store groups enables source_rows for publication (dependency-r08-r08)
- Expand account/store, load dictionary, map lines, then publish (dependency-r08-r10)
- Structured data preparation workflow for deliverable-specific outputs (data-preparation-workflow)

## Execution Checklist
1. Confirm starting_stock contains base_worksheet and period_expanded
2. Check if account_expanded and store_expanded are available
3. If missing, execute:
   - expand_account (produces account_expanded)
   - expand_store (produces store_expanded)
4. Verify source_rows appears in available_outputs
5. When source_rows is available, execute:
   - publish (submit deliverable)

## Cautions
- Work unit constraints may limit operation sequence
- Verify required_output (source_rows) availability before publishing
- Avoid redundant expansions if source_rows is already available
- Do not apply map_lines or aggregate if not required for deliverable
- Publication must occur only when source_rows is fully realized

Current observations and environment feedback always override this skill.