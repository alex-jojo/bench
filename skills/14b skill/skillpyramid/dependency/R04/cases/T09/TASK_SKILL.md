# Source Posting Register Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process a worksheet to deliver source_rows containing period, store, source account, and signed amount data.

## Possible Strategies
1. Expand store, account, and period groups sequentially to unlock source_rows (per dependency-r04-r08)
2. Avoid mapping or aggregation operations that would replace source_rows (per dependency-r04-r20)
3. Verify source_rows availability before publishing

## Retrieved Lessons
- From **group-expansion-sequence-for-data-unlocking**: Sequential group expansion (store → account → period) is critical for data unlocking
- From **dependency-r04-r08**: All three group expansions are required to reveal source_rows
- From **dependency-r04-r20**: Mapping operations must be avoided when deliverable is source_rows
- From **dependency-r04-r02**: Store expansion is a prerequisite for account expansion in nested structures

## Execution Checklist
1. Expand store group (expand_store) to unlock nested account data
2. Expand account group (expand_account) to access detailed records
3. Expand period group (expand_period) to reveal time-bound source_rows
4. Confirm source_rows appears in available_outputs after period expansion
5. Publish worksheet when source_rows meets deliverable requirements

## Cautions
- Never apply map_lines or aggregate operations - they replace source_rows with mapped_rows/store_totals
- Work units (3) exactly match required expansions (3 steps) - no room for extra operations
- Publication will end the order immediately - verify deliverable completeness before finalizing
- If source_rows remains missing after all expansions, consider inspecting for hidden prerequisites

Current observations and environment feedback always override this skill.