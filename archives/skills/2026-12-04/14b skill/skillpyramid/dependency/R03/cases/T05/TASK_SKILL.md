# Reporting-Line Assignment for Original Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping workflow to deliver original postings with reporting lines assigned, requiring account indexing and mapping operations.

## Possible Strategies
Generate account index first via dictionary attachment and indexing, then use mapping operation to assign lines to postings, ensuring prerequisites are met in sequence.

## Retrieved Lessons
- **dependency-r03-r06**: map_lines requires account index prerequisite and source rows availability
- **dependency-r03-r15**: mapping depends on source rows and account index being present
- **dependency-r03-r17**: account index is mandatory for mapping operations and requires dictionary attachment

## Execution Checklist
1. **Verify dictionary attachment**: If `dictionary_attached` is missing, apply `load_dictionary` to attach the account dictionary (costs 1 work unit)
2. **Generate account index**: Apply `index_accounts` to link source accounts to supplier keys (costs 1 work unit)
3. **Confirm source rows availability**: If `source_rows` are missing, inspect worksheet and consider expanding store/account groups (though `store_expanded` is in starting_stock)
4. **Execute mapping**: Apply `map_lines` to assign reporting lines to postings (costs 1 work unit), which produces required `mapped_rows`
5. **Finalize delivery**: Use `publish` to submit the completed worksheet (costs 0 work units)

## Cautions
- Avoid redundant index generation if `account_index` is already present
- Ensure sufficient work units (minimum 3 units required for dictionary load, index, and map operations)
- Verify output validity before final publication - inspect `available_outputs` to confirm `mapped_rows` is present
- If `source_rows` are missing despite `store_expanded` being present, consider expanding account groups or re-examining data structure assumptions
- Do not apply `aggregate` or other unrelated operations that would void the candidate

Current observations and environment feedback always override this skill.