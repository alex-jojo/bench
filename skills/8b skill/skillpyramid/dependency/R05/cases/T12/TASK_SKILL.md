# Generate Mapped Rows for Reporting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `mapped_rows` by mapping source postings to reporting lines using the attached account dictionary, ensuring year-end adjustments remain separated while preserving signed amounts.

## Possible Strategies
1. Confirm `dictionary_attached` is available from starting_stock
2. Execute `map_lines` to create `mapped_rows` from source data
3. Validate `mapped_rows` meets delivery requirements before publication

## Retrieved Lessons
- **dependency-r05-r17**: Requires `load-dictionary` first, but `dictionary_attached` is already in starting_stock
- **dependency-r05-r06**: Reuses dictionary attachment for mapping, but no additional expansion is needed
- **load-dictionary**: Confirmed available in starting_stock; no need to reattach
- **dependency-r05-r10**: Group expansion is skipped to preserve separate year-end entries

## Execution Checklist
1. **Verify prerequisites**: Confirm `dictionary_attached` exists in `available_outputs` via `inspect`  
2. **Map postings**: Call `map_lines` to produce `mapped_rows`  
3. **Validate output**: Use `inspect` to confirm `mapped_rows` appears in `available_outputs`  
4. **Publish deliverable**: Execute `publish` when worksheet meets requirements  

## Cautions
- Do not expand period/store groups to avoid merging year-end adjustment entries  
- Ensure `map_lines` is only applied once (single-use operation)  
- Verify `dictionary_attached` is present before mapping to avoid voiding the candidate  
- Preserve signed amounts by avoiding unintended aggregations or transformations  

Current observations and environment feedback always override this skill.