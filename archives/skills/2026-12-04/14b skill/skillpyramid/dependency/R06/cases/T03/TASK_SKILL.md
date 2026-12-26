# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by mapping reporting lines to original postings, following structured dependencies and resource constraints.

## Possible Strategies
1. Expand store group to generate source rows (if missing)
2. Index accounts to create account index
3. Map lines to assign reporting lines
4. Publish when deliverable is complete

## Retrieved Lessons
- **dependency-r06-r08**: Store expansion generates source rows for mapping
- **data-preparation-output-workflow**: Structured dependency management for worksheet processing
- **dependency-r06-r07**: Indexing accounts is prerequisite for mapping lines

## Execution Checklist
1. Check if `source_rows` is missing from available outputs
   - If missing, execute `expand_store` to generate source rows
2. Ensure `account_index` is available
   - If missing, execute `index_accounts` (may require `dictionary_attached`)
3. Apply `map_lines` to assign reporting lines to source rows
4. Verify `mapped_rows` appears in available outputs
5. Execute `publish` to submit deliverable

## Cautions
- Avoid redundant expansions of already processed groups
- Verify work unit availability before processing steps
- Ensure no prior mapping operations have been performed
- `index_accounts` may require `dictionary_attached` as prerequisite
- Publication requires `mapped_rows` but does not depend on expansion operations

Current observations and environment feedback always override this skill.