# Generate Mapped Rows for Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by attaching the account dictionary and applying mapping logic for reporting-line detail outputs.

## Possible Strategies
1. Attach the account dictionary using `load_dictionary` to establish linkage
2. Use `map_lines` to assign reporting lines to original postings from `base_worksheet`
3. Verify `mapped_rows` is available via `inspect`
4. Publish the worksheet when `mapped_rows` meets delivery requirements

## Retrieved Lessons
- **dependency-r05-r17**: Requires dictionary attachment before mapping operations
- **dependency-r05-r06**: Demonstrates dictionary reuse for mapping workflows
- **expand-groups-for-source-rows**: Highlights dictionary as prerequisite for group expansions

## Execution Checklist
1. **Check dictionary status**: Verify `dictionary_attached` is in `available_outputs` (initially missing)
2. **Load dictionary**: Execute `load_dictionary` to attach account dictionary (costs 1 call)
3. **Map postings**: Call `map_lines` to produce `mapped_rows` (costs 1 call)
4. **Verify output**: Use `inspect` to confirm `mapped_rows` appears in `available_outputs` (costs 0)
5. **Publish result**: Execute `publish` when worksheet meets delivery requirements (costs 0)

## Cautions
- Dictionary attachment is mandatory for all mapping operations
- `map_lines` is single-use - cannot reapply if already performed
- Mapped rows replace source rows in worksheet
- Ensure 4 work units remain for potential inspections or rework

Current observations and environment feedback always override this skill.