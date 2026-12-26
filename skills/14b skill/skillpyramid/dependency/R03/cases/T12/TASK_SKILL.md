# Year-End Adjustment Mapping Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping workflow targeting `mapped_rows` output while preserving year-end adjustment entries

## Possible Strategies
1. Verify source_rows availability through period expansion (if missing)
2. Leverage pre-attached dictionary and existing account index
3. Execute map_lines with proper parameters
4. Confirm output meets deliverable requirements

## Retrieved Lessons
- **dependency-r03-r06**: Confirmed workflow sequence of dictionary loading, account indexing, line mapping, and publication
- **data-preparation-mapping-workflow**: Established group expansion prerequisites and sequential tool application
- **dependency-r03-r08**: Demonstrated store/account/period group expansion to generate source rows

## Execution Checklist
1. [Check] Confirm availability of `source_rows` in available_outputs
   - If missing: Apply `expand_period` to unlock source rows
2. [Check] Validate `account_index` and `dictionary_attached` are present (already in starting_stock)
3. [Action] Apply `map_lines` to assign reporting lines to source postings
   - Preserves year-end adjustment entries with equal signed amounts
4. [Check] Verify `mapped_rows` output exists and matches required format
5. [Action] Execute `publish` when deliverable requirements are fully satisfied

## Cautions
- Avoid redundant expansions that may consume work units
- Ensure adjustment entries are preserved during mapping
- Monitor work unit consumption (3 units available) to avoid exhaustion
- Do not apply `load_dictionary` or `index_accounts` if outputs are already in starting_stock

Current observations and environment feedback always override this skill.