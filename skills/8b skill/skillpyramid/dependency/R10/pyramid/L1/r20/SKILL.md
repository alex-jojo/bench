---
name: dependency-r10-r20
description: |
  Expand account and period groups using the shared `expand-group` skill to generate `source_rows`, then publish directly.
---

### Expand Account and Period Groups to Generate source_rows

#### **Purpose**  
Expand account and period groups using the shared `expand-group` skill to generate `source_rows`, then publish directly without unnecessary processing steps.

#### **When to Use**  
- When the deliverable requires row-level source data (`source_rows`) and the worksheet contains `dictionary_attached`.  
- When no aggregation, mapping, or additional grouping is needed.  

#### **Inputs / Expected Context**  
- The worksheet must contain `dictionary_attached` for account expansion.  
- The target output must be `source_rows` (implying no aggregation or mapping).  

#### **Workflow**  
1. [reuse skill: expand-group | when: expand account group | provides: account_expanded]  
2. [reuse skill: expand-group | when: expand period group | provides: period_expanded]  
3. Verify `source_rows` is available in `available_outputs` (generated after step 2).  
4. Publish the worksheet once `source_rows` meets the deliverable criteria.  

#### **Verification**  
- Confirm `account_expanded` and `period_expanded` are present in `available_outputs`.  
- Ensure publication succeeds after `source_rows` is available.  

#### **Constraints / Guardrails**  
- This operation is irreversible and voids the candidate if applied after the required output is already present.  
- Requires both `account_expanded` and `period_expanded` to be the outermost remaining groups.  
- Cannot be used for aggregated outputs (`store_totals`) or mapped rows (`mapped_rows`).  

#### **Output**  
- `source_rows` directly satisfies the deliverable by leveraging the shared `expand-group` skill for group expansion.
