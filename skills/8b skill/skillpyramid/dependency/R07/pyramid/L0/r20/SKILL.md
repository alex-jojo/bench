---
name: dependency-r07-r20
description: |
  Provisional Skill: **Group Expansion and Mapping for Source Postings**
---

### Provisional Skill: **Group Expansion and Mapping for Source Postings**

**Supported Rules:**  
1. **Expand Account and Store Groups First:**  
   - Expand `account_expanded` and `store_expanded` to unlock access to `source_rows` (initially missing) and ensure grouping keys for aggregation.  
   - **Observation:** In trajectory R20, `source_rows` became available after `expand_store`, indicating that expanding store groups is critical for accessing the required source data.  

2. **Map Lines to Assign Reporting Details:**  
   - Use `map_lines` to link original postings to their period, store, source account, and signed amount.  
   - **Observation:** `mapped_rows` was produced after `map_lines`, aligning with the deliverable requirement to "assign a reporting line to each original posting."  

3. **Avoid Unnecessary Aggregation:**  
   - Aggregation (`store_totals`) is not required if the deliverable only needs individual postings (`source_rows` or `mapped_rows`).  
   - **Observation:** Trajectory R20 included `aggregate` but failed to publish successfully, suggesting that aggregation might have been redundant or misaligned with the target output.  

**Applicability:**  
This skill applies when the deliverable requires individual source postings with detailed metadata (period, store, account, amount) rather than aggregated totals. It assumes the starting stock includes `base_worksheet`, `period_expanded`, and `dictionary_attached`.  

**Unresolved Cases:**  
- **Ambiguity in Aggregation Necessity:** If the deliverable requires both individual postings and totals, `aggregate` may be needed. However, in this case, the publication failure suggests it was unnecessary.  
- **Order of Operations:** While `expand_account` and `expand_store` are critical, the exact sequence (e.g., `expand_account` before `expand_store`) may vary depending on data structure.  

**Citations:**  
- Trajectory R20: `expand_store` unlocked `source_rows`, and `map_lines` produced `mapped_rows` (step 3–4).  
- Terminal feedback: Publication failed despite completing `mapped_rows` and `store_totals`, indicating potential misalignment with the deliverable's requirements.  

**Alternative Explanations:**  
- The publication rejection might stem from missing prerequisites (e.g., unprocessed `account_index` or unexpanded `period_expanded`), though these were already addressed in the trajectory.  
- The target may implicitly require both `mapped_rows` and `store_totals`, necessitating `aggregate` despite the deliverable's phrasing.  

This skill prioritizes direct mapping of source data while avoiding superfluous steps, ensuring minimal calls and alignment with the deliverable's explicit requirements.
