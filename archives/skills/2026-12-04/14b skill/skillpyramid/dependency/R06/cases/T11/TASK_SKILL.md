# Source Posting Register Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate worksheet source_rows containing original postings with period, store, source account, and signed amount fields

## Possible Strategies
1. Expand store group to materialize source_rows (per dependency-r06-r08)
2. Verify deliverable completeness through inspection
3. Publish when source_rows meets requirements

## Retrieved Lessons
- **dependency-r06-r08**: Store expansion generates source_rows when required (observed in trajectory R08)
- **data-preparation-output-workflow**: Manage dependencies between worksheet outputs while respecting resource constraints
- **dependency-r06-r10**: Map lines requires period/store expansion and account indexing, but not needed here since deliverable is source_rows

## Execution Checklist
1. Confirm source_rows is missing from available_outputs (initially_missing_outputs)
2. Apply `expand_store` to generate source_rows (produces store_expanded and unlocks source_rows)
3. Use `inspect` to verify source_rows contains required fields (period, store, source account, signed amount)
4. Apply `publish` when deliverable requirements are met

## Cautions
- Avoid redundant expansions: Store group only needs to be expanded once
- Verify work unit consumption: Expansion costs 1 work unit, leaving 1 remaining for inspection
- Do not apply map_lines or index_accounts unless deliverable requires mapped_rows

Current observations and environment feedback always override this skill.