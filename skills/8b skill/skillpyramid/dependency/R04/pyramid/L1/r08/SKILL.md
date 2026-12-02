---
name: dependency-r04-r08
description: |
  Expand Store, Account, and Period Groups Enables Publication of Source Rows
---

### Expand Store, Account, and Period Groups Enables Publication of Source Rows

#### **Purpose**  
Expand the `store`, `account`, and `period` groups to unlock `source_rows` for publication. This skill delegates foundational expansions to reusable atomic skills, ensuring minimal calls and adherence to single-use processing rules.

#### **When to Use**  
Use this skill when the deliverable requires `source_rows` and the base worksheet includes `account_index` and `dictionary_attached`. It assumes all three group expansions (`store`, `account`, `period`) are necessary for `source_rows` availability.

#### **Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `account_index` and `dictionary_attached` must be available from `starting_stock`.  
- The `expand-store` skill must be accessible for reuse.  

#### **Workflow**  
1. [reuse skill: expand-store | when: expand_store | provides: store_expanded]  
2. [reuse skill: expand-account | when: expand_account | provides: account_expanded]  
3. [reuse skill: expand-period | when: expand_period | provides: period_expanded]  
4. Inspect `available_outputs` to confirm `source_rows` is unlocked.  
5. Publish the worksheet if `source_rows` matches the deliverable criteria.  

#### **Verification**  
Confirm `store_expanded`, `account_expanded`, and `period_expanded` appear in `available_outputs` after steps 1–3. Use `inspect` to validate `source_rows` availability before publication.  

#### **Constraints / Guardrails**  
- Processing is single-use: Reapplying any expansion voids the candidate.  
- Requires `starting_stock` to contain the base worksheet, `account_index`, and `dictionary_attached`.  
- Cannot omit expansions: All three groups must be expanded to unlock `source_rows`.  

#### **Output**  
The `source_rows` deliverable, enabled by reusable expansions of `store`, `account`, and `period` groups.
