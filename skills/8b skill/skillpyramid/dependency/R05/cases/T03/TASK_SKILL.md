# Generate Mapped Rows for Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by attaching the account dictionary and applying mapping logic for reporting-line detail outputs.

## Possible Strategies
1. Attach the account dictionary using `load_dictionary` to enable account-to-reporting-line linkage
2. Execute `map_lines` to assign reporting lines to source postings
3. Verify `mapped_rows` is available in `available_outputs` via `inspect`
4. Publish the worksheet when requirements are met

## Retrieved Lessons
- **load-dictionary**: Mandatory prerequisite for all mapping operations; ensures account dictionary linkage
- **dependency-r05-r17**: Direct mapping from source data to reporting lines using dictionary linkage
- **dependency-r05-r06**: Reuse dictionary attachment for mapping operations when `dictionary_attached` is available

## Execution Checklist
- Confirm `base_worksheet` is in `available_outputs` (starting_stock)
- Call `load_dictionary` to produce `dictionary_attached` (cost: 1 call, 1 work unit)
- Verify `dictionary_attached` appears in `available_outputs` via `inspect`
- Call `map_lines` to produce `mapped_rows` (cost: 1 call, 1 work unit)
- Check `mapped_rows` is in `available_outputs` via `inspect` (required output)
- If all checks pass, call `publish` to submit the worksheet (cost: 1 call, 0 work units)

## Cautions
- Cannot reuse `load_dictionary` or `map_lines` if already performed (single-use operations)
- Ensure 2 calls remain after dictionary attachment and mapping (total calls: 3 max)
- Work units must cover: load_dictionary (1) + map_lines (1) + publish (0) = 2 units
- Do not perform unnecessary expansions (account/period/store) unless required for other outputs

Current observations and environment feedback always override this skill.