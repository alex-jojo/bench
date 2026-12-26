# Source Posting Register Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `source_rows` containing one original posting per row with period, store, source account, and signed amount fields using worksheet processing tools.

## Possible Strategies
1. Load account dictionary to enable indexing
2. Index accounts to prepare for mapping
3. Expand period groups to unlock source rows
4. Validate output completeness before publishing

## Retrieved Lessons
- Store expansion requires account indexing (dependency-r11-r02)
- Period expansion unlocks source rows when combined with account indexing (dependency-r11-r08)
- Mapping requires prior period expansion and account indexing (dependency-r11-r05)
- Account indexing must precede all mapping operations (dependency-r11-r10)

## Execution Checklist
1. [Check if dictionary_attached exists] If missing, apply load_dictionary first
2. [Check if account_index exists] If missing, apply index_accounts using dictionary_attached
3. Apply expand_period to generate period_expanded and source_rows
4. Verify source_rows contains period, store, source account, and signed amount fields
5. Publish when source_rows meets deliverable requirements

## Cautions
- Resource constraints (3 work units, 5 calls) require precise sequencing
- Single-use processing tools risk voiding the order if misapplied
- Output validation must occur before final publish to avoid submission errors
- Expanding store or account groups may be unnecessary for this deliverable
- Never apply operations without confirming prerequisite outputs are available

Current observations and environment feedback always override this skill.