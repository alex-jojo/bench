# Store Close Aggregate Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform financial ledger closure to generate period-specific store totals for reporting, leveraging pre-expanded store data and account mappings.

## Possible Strategies
1. **Load the account dictionary** to establish mapping relationships between accounts and supplier records.
2. **Index accounts** to create a batch index for efficient data linking.
3. **Map lines** to assign reporting lines to original postings, ensuring alignment with store and period groupings.
4. **Aggregate** store-level data using the mapped rows to produce `store_totals`.
5. **Publish** the finalized worksheet once all prerequisites are met.

## Retrieved Lessons
- **dependency-r09-r07**: Sequence `load_dictionary → index_accounts → map_lines → aggregate` reliably generates `store_totals` when pre-structured data (e.g., `store_expanded`) is available.
- **dependency-r09-r18**: While `account_expanded` is required for publication in some workflows, this task focuses on `store_totals`, which is produced directly via `aggregate` without requiring account-level expansion.
- **dependency-r09-r06**: Minimize redundant operations (e.g., avoid unnecessary expansions) to adhere to the "fewest calls" constraint.

## Execution Checklist
- **Load Dictionary**: Use `load_dictionary` to attach the account dictionary (required for `map_lines`).  
- **Index Accounts**: Apply `index_accounts` to build the batch index linking source accounts to supplier records.  
- **Map Lines**: Execute `map_lines` to assign reporting lines to original postings, ensuring alignment with store and period groupings.  
- **Aggregate Data**: Run `aggregate` to produce `store_totals` using the mapped rows and pre-expanded store data.  
- **Publish**: Submit the worksheet via `publish` once `store_totals` is available and all prerequisites are met.  

## Cautions
- **Prerequisite Checks**: Ensure `dictionary_attached` and `account_index` are available before invoking `map_lines` or `aggregate`.  
- **Avoid Redundancy**: Do not expand account or period groups unless explicitly required by the task (e.g., if `source_rows` lack pre-structured accounts).  
- **Resource Management**: Monitor work units and release candidates to avoid exceeding limits.  
- **Publication Validity**: `publish` is only valid when `store_totals` is present and all required outputs (e.g., `mapped_rows`, `store_expanded`) are available.  

Current observations and environment feedback always override this skill.