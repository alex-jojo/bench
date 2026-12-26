# Reporting-Line Assignment Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structured worksheet mapping to deliver `mapped_rows` with reporting lines assigned to original postings, leveraging pre-expanded groups and available resources.

## Possible Strategies
Follow the proven sequence from dependency-r06-r06 and dependency-r06-r10: 
1. Attach dictionary (if missing) to enable account indexing
2. Index accounts to link postings to supplier records
3. Expand store group to expose source rows
4. Map lines to assign reporting lines
5. Publish when deliverable is complete

## Retrieved Lessons
- **dependency-r06-r06**: Confirmed that `load_dictionary` → `index_accounts` → `map_lines` is core for reporting-line assignment when prerequisites are met
- **dependency-r06-r10**: Validated that expanding period/store groups precedes indexing and mapping
- **data-preparation-output-workflow**: Emphasized dependency order and resource constraints for structured worksheet processing

## Execution Checklist
1. **Verify prerequisites**:
   - Confirm `dictionary_attached` exists (use `load_dictionary` if missing)
   - Confirm `account_expanded` and `period_expanded` are available (already in starting_stock)
2. **Prepare data**:
   - Run `index_accounts` to generate `account_index` (requires dictionary)
   - Run `expand_store` to expose `source_rows` (critical for mapping)
3. **Execute mapping**:
   - Apply `map_lines` to assign reporting lines to source postings
4. **Finalize**:
   - Use `publish` when `mapped_rows` appears in available_outputs
   - Ensure work_units ≥1 before each processing step

## Cautions
- Avoid reusing operations already performed by the supplier (single-use constraint)
- Do not apply `map_lines` without `source_rows` and `account_index`
- Confirm `dictionary_attached` is present before indexing accounts
- Monitor work_units (4 available) to avoid exhausting resources mid-flow

Current observations and environment feedback always override this skill.