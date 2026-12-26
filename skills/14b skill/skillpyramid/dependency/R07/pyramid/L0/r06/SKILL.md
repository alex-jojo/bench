---
name: dependency-r07-r06
description: |
  Provisional Skill: **Map Lines After Dictionary and Indexing**
---

### Provisional Skill: **Map Lines After Dictionary and Indexing**

**Supported Rules**  
- When the required output is `mapped_rows`, **load_dictionary** and **index_accounts** must be completed before **map_lines**.  
- **Publish** is valid only after `mapped_rows` is generated and all prerequisites are met.  

**Applicability**  
This sequence was confirmed in trajectory **R06**, where:  
1. `load_dictionary` attached the account dictionary (prerequisite for indexing).  
2. `index_accounts` created `account_index` (prerequisite for mapping).  
3. `map_lines` produced `mapped_rows` (fulfilling the deliverable).  
4. `publish` succeeded with no remaining errors.  

**Unresolved Cases**  
- **Untested Possibility**: Could `expand_account` or `expand_store` be required if the worksheet lacks exposed groups? (Not tested here, as `account_expanded`/`store_expanded` were already in starting_stock.)  
- **Evidence Rules Out**: Directly calling `map_lines` without `load_dictionary` or `index_accounts` would fail (as observed in other cases where prerequisites are missing).  

**Alternative Explanations**  
- The order of `load_dictionary` and `index_accounts` might be reversed if the dictionary is not strictly needed for indexing (not confirmed here).  
- If `mapped_rows` were already present in starting_stock, skipping steps 1–3 would be valid.  

**Cited Evidence**  
- Trajectory **R06** steps 1–4, where the sequence succeeded with 4 optimal calls.  
- Terminal outcome: `task_success` with `correct_submission` and `necessary_output_process_score=1.0`.
