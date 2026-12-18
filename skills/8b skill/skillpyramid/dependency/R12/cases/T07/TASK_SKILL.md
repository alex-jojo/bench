# Reporting-Line Assignment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by attaching the account dictionary, expanding required groups, and mapping source postings to reporting lines.

## Possible Strategies
1. Load the account dictionary to enable mapping
2. Expand period group to unlock source rows
3. Map source rows to reporting lines using dictionary linkage
4. Publish the completed worksheet

## Retrieved Lessons
- Use `load_dictionary` to attach the account dictionary (prerequisite for mapping)
- Expand period group with `expand_period` to access source rows
- Apply `map_lines` after dictionary attachment and group expansions
- Publish only when `mapped_rows` is confirmed

## Execution Checklist
1. **Check dictionary status**: Confirm `dictionary_attached` is missing from `available_outputs`
2. **Load dictionary**: Call `load_dictionary` to attach the account dictionary
3. **Expand period**: Use `expand_period` to open the period group (required for source rows)
4. **Verify source rows**: Confirm `source_rows` are accessible via `inspect`
5. **Map postings**: Execute `map_lines` to assign reporting lines to original postings
6. **Publish results**: Call `publish` when `mapped_rows` appears in `available_outputs`

## Cautions
- Missing dictionary attachment voids the mapping process
- Period expansion is required to unlock source rows
- Work unit limits (4 available) restrict parallel operations
- Publication ends the order immediately upon submission
- Cannot reuse `load_dictionary` if `dictionary_attached` already exists

Current observations and environment feedback always override this skill.