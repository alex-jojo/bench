# Reporting Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `mapped_rows` by assigning reporting lines to original postings when account and period groups are pre-expanded, using minimal processing calls.

## Possible Strategies
1. Use pre-expanded account and period groups to unlock source rows via store expansion if needed.
2. Build account index and load dictionary to prepare for mapping.
3. Apply mapping directly to source rows to produce `mapped_rows`.
4. Validate deliverable and publish when requirements are met.

## Retrieved Lessons
- **dependency-r08-r06**: Confirmed that the sequence `index_accounts → load_dictionary → map_lines → publish` achieves the target with optimal call efficiency when prerequisites are met.
- **data-preparation-workflow**: Emphasizes verifying prerequisite operations (expansions, index/dictionary prep) before core processing.
- **dependency-r08-r17**: Highlights that `load_dictionary` must precede `map_lines` to ensure valid account mappings.

## Execution Checklist
1. **Verify source_rows availability**:
   - If `source_rows` is missing, execute `expand_store` to unlock it via store group expansion.
2. **Ensure account index is built**:
   - If `account_index` is missing, run `index_accounts` to link source accounts to supplier records.
3. **Attach account dictionary**:
   - If `dictionary_attached` is missing, execute `load_dictionary` to prepare for mapping.
4. **Map source postings to reporting lines**:
   - Run `map_lines` to produce the required `mapped_rows` output.
5. **Validate deliverable**:
   - Confirm `mapped_rows` is present in `available_outputs` and matches the work order's `required_output`.
6. **Publish worksheet**:
   - Execute `publish` to submit the completed worksheet.

## Cautions
- Avoid reusing operations already performed by the supplier (e.g., do not re-expand groups if they are already open).
- Ensure `account_index` and `dictionary_attached` are available before calling `map_lines`.
- Monitor work units: `map_lines` consumes 1 work unit, and publication costs zero.
- If `source_rows` is missing and `expand_store` fails, consider alternative expansion strategies or verify supplier data integrity.

Current observations and environment feedback always override this skill.