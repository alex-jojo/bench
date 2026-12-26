# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver original postings with reporting lines assigned to each source account, producing `mapped_rows` as the required output.

## Possible Strategies
1. **Prerequisite Validation**: Confirm availability of `source_rows` and pre-processed expanded groups (`account_expanded`, `store_expanded`) from starting stock.
2. **Indexing and Dictionary Attachment**: Apply `index_accounts` and `load_dictionary` to prepare for mapping if `account_index` and `dictionary_attached` are missing.
3. **Mapping Execution**: Use `map_lines` to assign reporting lines to postings, generating `mapped_rows`.
4. **Final Publication**: Submit the worksheet via `publish` once deliverable is met.

## Retrieved Lessons
- **dependency-r12-r06** confirms the sequence `index_accounts` → `load_dictionary` → `map_lines` is necessary to produce `mapped_rows`, even if `account_index` or `dictionary_attached` are missing from starting stock.
- **dependency-r12-r20** suggests that `source_rows` may require prior expansion of `period` groups if not already available in starting stock.
- **structured-data-processing-workflow** emphasizes modular sequencing: expansions first, then dictionary attachment, then mapping, then aggregation (if needed).

## Execution Checklist
1. **Source Rows Availability**:
   - Check if `source_rows` is in `available_outputs`.
   - If missing, apply `expand_period` to generate them (as seen in R20).

2. **Indexing and Dictionary Setup**:
   - If `account_index` is missing, apply `index_accounts` to build the batch index.
   - If `dictionary_attached` is missing, apply `load_dictionary` to attach the account dictionary.

3. **Mapping Execution**:
   - Apply `map_lines` to assign reporting lines to postings, producing `mapped_rows`.
   - Ensure `source_rows` and `account_index` are prerequisites for this step.

4. **Publication**:
   - Confirm `mapped_rows` is present in `available_outputs`.
   - Use `publish` to submit the worksheet.

## Cautions
- **Work Units**: Ensure at least 3 work units remain for `index_accounts`, `load_dictionary`, and `map_lines`.
- **Redundant Expansions**: Avoid re-expanding groups (`expand_account`, `expand_store`) if their outputs are already in `starting_stock`.
- **Missing Prerequisites**: If `map_lines` fails, inspect `available_outputs` to verify `source_rows` and `account_index` are present.
- **Publication Check**: Only publish when `mapped_rows` is explicitly available and matches the deliverable format.

Current observations and environment feedback always override this skill.