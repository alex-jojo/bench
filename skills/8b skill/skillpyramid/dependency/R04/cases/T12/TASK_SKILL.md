# Map Reporting Lines for Year-End Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Map source postings to reporting lines using available indices and dictionaries, ensuring year-end adjustment entries remain separate and intact.

## Possible Strategies
1. Expand the period group to unlock source rows for mapping.
2. Use the attached dictionary and expanded groups to assign reporting lines.
3. Publish the worksheet once mapped_rows is confirmed.

## Retrieved Lessons
- **Period Expansion Prerequisite**: Expand the period group (`expand_period`) to access source rows, as `source_rows` are locked behind period expansion.
- **Dictionary Attachment**: The `dictionary_attached` output from `starting_stock` enables accurate line assignment.
- **Efficient Workflow**: Prioritize expanding the period group first to unlock source rows before mapping.

## Execution Checklist
- **Confirm Period Expansion**: Check if `period_expanded` is in `available_outputs`. If not, execute `expand_period` (1 call).  
- **Map Lines**: Apply `map_lines` to assign reporting lines using `source_rows` (now accessible after period expansion) and the attached dictionary. (1 call)  
- **Publish**: Submit the worksheet with `mapped_rows` once confirmed. (1 call)  

## Cautions
- **Missing Period Expansion**: Without `period_expanded`, `source_rows` remain inaccessible, blocking mapping.  
- **Preserve Entries**: Ensure the year-end adjustment batch's separate entries are not merged during mapping.  
- **Work Unit Limit**: Only 3 work units are available; prioritize critical steps (expansion, mapping, publication) to avoid resource exhaustion.  

Current observations and environment feedback always override this skill.