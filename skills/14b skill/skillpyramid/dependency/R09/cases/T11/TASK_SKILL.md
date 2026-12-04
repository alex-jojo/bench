# Worksheet Data Expansion and Mapping

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process worksheet data to deliver original postings with period, store, source account, and signed amount fields

## Possible Strategies
1. Expand required groups (period and account) to generate source_rows
2. Reuse pre-existing store_expanded from starting_stock
3. Publish when source_rows output is complete

## Retrieved Lessons
- From dependency-r09-r08: Expanding account group generates source_rows when required deliverable is source_rows
- From dependency-r09-r15: Account expansion is prerequisite for mapping operations
- From dependency-r09-r13: Store expansion is prerequisite for account expansion

## Execution Checklist
1. Check if period_expanded is available (initially missing)
   - If missing, execute expand_period (costs 1 work unit)
2. Check if account_expanded is available (initially missing)
   - If missing, execute expand_account (costs 1 work unit)
3. Verify source_rows is available in available_outputs
4. Execute publish when source_rows meets deliverable requirements

## Cautions
- Avoid reusing already-performed operations (single-use processing)
- Ensure work units are sufficient for required operations (max 2 allowed)
- Verify all grouping expansions are completed before publishing
- If source_rows remains missing after expansions, consider alternative workflows

Current observations and environment feedback always override this skill.