# Assign Reporting Lines While Preserving Adjustments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts in the year-end adjustment batch while preserving separate entries, including equal signed amounts.

## Possible Strategies
1. Use pre-established account-index and dictionary_attached resources
2. Apply map_lines tool to source_rows using the attached dictionary
3. Ensure year-end adjustment entries remain unaltered
4. Validate output matches required_output criteria

## Retrieved Lessons
- Use map_lines with account_index and dictionary_attached for line assignment
- Preserve base_worksheet structure when processing adjustments
- Follow tool-driven workflow for output materialization

## Execution Checklist
1. Confirm account_index and dictionary_attached are available
2. Apply map_lines to source_rows using attached dictionary
3. Verify mapped_rows contains assigned lines
4. Check year-end adjustment entries remain intact
5. Publish when mapped_rows meets requirements

## Cautions
- Avoid reprocessing already mapped rows
- Ensure map_lines doesn't modify adjustment batch entries
- Verify work_units are sufficient for operation
- Confirm period_expanded is properly applied
- Check that source_rows include adjustment entries