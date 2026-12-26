# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings while preserving year-end adjustment entries, using minimal calls and available prerequisites.

## Possible Strategies
1. Expand account groups to unlock `source_rows` if missing
2. Use existing `dictionary_attached` and `account_index` to map lines
3. Publish immediately when `mapped_rows` is available

## Retrieved Lessons
- From **dependency-r08-r10**: Expanding account groups and loading dictionaries are prerequisites for mapping, but existing `dictionary_attached` may eliminate redundant steps
- From **dependency-r08-r06**: Mapping workflow requires `account_index` and `dictionary_attached` but avoids unnecessary aggregation
- From **data-preparation-workflow**: Verify `source_rows` availability before mapping, and ensure no redundant expansions

## Execution Checklist
1. **Check for source_rows**: If missing, expand_account to generate account_expanded (required for source_rows)
2. **Verify prerequisites**: Confirm `dictionary_attached` and `account_index` are present in starting_stock
3. **Map lines**: Apply map_lines to assign reporting lines to postings
4. **Publish**: Submit worksheet when `mapped_rows` is available in available_outputs

## Cautions
- Avoid expanding store or period groups unless source_rows are explicitly missing
- Do not apply map_lines without confirmed source_rows and dictionary attachment
- Ensure year-end adjustment entries remain unaltered during processing
- Monitor work_units (max 3) to avoid exhausting resources during expansion/mapping

Current observations and environment feedback always override this skill.