

### Reusable Skill: Target-Oriented Operation Sequencing with Dependency Checks

**Supported Rules:**
1. **Direct Expansion Rule**:  
   - **Applicability**: When the required output is a direct expansion of a group (e.g., `store_expanded`, `period_expanded`, `account_expanded`).  
   - **Sequence**: Expand the corresponding group (`expand_store`, `expand_period`, or `expand_account`) directly.  
   - **Example**: For `store_expanded`, perform `expand_store` followed by `publish`.  

2. **Dictionary-Driven Mapping Rule**:  
   - **Applicability**: When the required output involves mapping lines (e.g., `mapped_rows`).  
   - **Sequence**:  
     1. Load the account dictionary (`load_dictionary`).  
     2. Expand the account group (`expand_account`).  
     3. Map lines to source accounts (`map_lines`).  
     4. Publish.  
   - **Example**: For `mapped_rows`, execute `load_dictionary → expand_account → map_lines → publish`.  

3. **Aggregation Rule**:  
   - **Applicability**: When the required output is a summary (e.g., `store_totals`).  
   - **Sequence**:  
     1. Load the account dictionary (`load_dictionary`).  
     2. Expand the account group (`expand_account`).  
     3. Map lines to source accounts (`map_lines`).  
     4. Aggregate data by grouping keys (`aggregate`).  
     5. Publish.  
   - **Example**: For `store_totals`, execute `load_dictionary → expand_account → map_lines → aggregate → publish`.  

4. **Prerequisite-Driven Ordering**:  
   - **Applicability**: When intermediate outputs (e.g., `account_index`, `source_rows`) are required for downstream steps.  
   - **Sequence**: Ensure all prerequisites (e.g., `index_accounts`, `expand_store`) are completed before executing dependent tools.  
   - **Example**: For `account_expanded`, ensure `index_accounts` is completed before `expand_account`.  

**Unresolved Cases**:  
- **Ambiguity in Group Expansion Order**: Some trajectories (e.g., R03) expanded multiple groups (store, period, account) before the required output, but this may not always be necessary. Further analysis of dependencies is needed to generalize this.  
- **Failed Trajectories**: Cases like R11 and R12 failed due to missing prerequisites (e.g., `index_accounts` or `load_dictionary`), highlighting the need for strict dependency checks.  

**Applicability**:  
This skill applies to any task requiring the generation of a specific output (e.g., `store_expanded`, `mapped_rows`, `store_totals`) by following a predefined sequence of tools, ensuring dependencies are met.  

**Example Workflow**:  
For a target of `mapped_rows`:  
1. Use `inspect` to confirm `dictionary_attached` is missing.  
2. Execute `load_dictionary` to attach the dictionary.  
3. Expand the account group (`expand_account`).  
4. Map lines (`map_lines`).  
5. Publish the worksheet.  

This skill ensures minimal calls by prioritizing required operations and avoiding redundant steps.