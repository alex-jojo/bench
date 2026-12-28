# Reporting-Line Assignment for Publication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source accounts through hierarchical grouping and dictionary-based mapping to generate `mapped_rows` for publication.

## Possible Strategies
1. Expand the account group to materialize `account_expanded`.
2. Load the account dictionary to link source accounts to supplier record keys.
3. Map lines to original postings using `map_lines`.
4. Validate `mapped_rows` is generated and meets criteria.
5. Publish the worksheet once all prerequisites are satisfied.

## Retrieved Lessons
- **Hierarchical grouping**: Expand account first, then store (if needed), following the period → account → store sequence.
- **Dictionary loading**: Ensure `load_dictionary` is applied before mapping to avoid missing account context.
- **Single-use processing**: Reapplying tools like `expand_account` voids the candidate; apply each operation once.
- **Publication validation**: Confirm `mapped_rows` is explicitly generated before submitting.

## Execution Checklist
1. **Expand Account Group**  
   - Apply `expand_account` to materialize `account_expanded`.  
   - Verify `account_expanded` is present in available_outputs.  

2. **Load Account Dictionary**  
   - Use `load_dictionary` to attach the account dictionary.  
   - Confirm `dictionary_attached` is generated.  

3. **Map Lines to Postings**  
   - Execute `map_lines` to assign reporting lines.  
   - Check that `mapped_rows` is produced and matches the target deliverable.  

4. **Validate Outputs**  
   - Use `inspect` to confirm `mapped_rows` is valid and meets criteria.  
   - Ensure no missing prerequisites (e.g., `source_rows`, `store_expanded`).  

5. **Publish**  
   - Submit the worksheet via `publish` only after all outputs are validated.  
   - Finalize the order with `publish` once the worksheet meets the target.  

## Cautions
- **Order dependency**: Expand account before store if store expansion is required for mapping.  
- **Reusability**: Avoid reapplying `expand_account` or `map_lines` after they’ve been used.  
- **Publication constraints**: Publication fails if `mapped_rows` is incomplete or invalid.  
- **Environment feedback**: Prioritize actions based on current `available_outputs` and `initially_missing_outputs`.  

Current observations and environment feedback always override this skill.