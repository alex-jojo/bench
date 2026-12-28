# Map Lines for Source Postings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign reporting lines to source account postings while preserving year-end adjustment batch entries, leveraging pre-expanded store data and dictionary mappings.

## Possible Strategies
1. Confirm `store_expanded` contains source_rows from the base worksheet.  
2. Apply `map_lines` to generate `mapped_rows` using the `account_index` and `dictionary_attached` prerequisites.  
3. Publish when `mapped_rows` meets the deliverable criteria, ensuring year-end adjustments are preserved.  

## Retrieved Lessons
- **Grouped Process Flow**: Follow `index_accounts` → `map_lines` sequence to ensure proper account mapping (from `grouped-process-flow-for-deliverable-materialization`).  
- **Dictionary and Index Requirements**: `dictionary_attached` and `account_index` are critical for `map_lines` to function (from `dependency-r10-r06`).  

## Execution Checklist
1. **Check Prerequisites**:  
   - Confirm `dictionary_attached` and `account_index` are available (already in starting stock).  
   - Verify `store_expanded` contains `source_rows` (initially missing but present in base worksheet).  
2. **Apply `map_lines`**:  
   - Execute `map_lines` to assign reporting lines to original postings.  
3. **Validate Output**:  
   - Ensure `mapped_rows` is produced with preserved year-end adjustments.  
4. **Publish**:  
   - Submit worksheet via `publish` when `mapped_rows` is complete and meets deliverable criteria.  

## Cautions
- Avoid reapplying `map_lines` after publication, as it permanently voids the candidate.  
- Ensure `store_expanded` is correctly expanded to include source_rows; missing rows may disrupt mapping.  
- Use work units efficiently, as processing is single-use and irreversible.  
- Preserve year-end adjustments by not modifying `source_rows` or overriding mappings.  

Current observations and environment feedback always override this skill.