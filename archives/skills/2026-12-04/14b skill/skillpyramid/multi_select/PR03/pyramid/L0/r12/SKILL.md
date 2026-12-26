---
name: multi-select-pr03-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R12**
- **Check E (Data processing terms)** is **required** when `data_access` is **personal**.  
  - **Evidence**: In trajectory R12, `data_access: "personal"` and check E was applicable (reward: 1). The check verified presence of purpose limitations, access controls, and deletion terms.  
  - **Unresolved**: No data on whether this rule applies to `data_access: "anonymous"` or `"none"` (untested possibilities).  

- **Checks A (Entity identity)** and **B (Account ownership)** were applicable in this case but **no attribute conditions** were identified.  
  - **Evidence**: Both checks returned reward: 1 in R12, but no attributes explicitly triggered them (e.g., `supplier_name` matched `credential_name` for A, and `applicant_entity_id` matched `account_owner_entity_id` for B).  
  - **Unresolved**: No evidence links these checks to specific attributes (e.g., `supplier_tier`, `settlement_region`). Their applicability may depend on other attributes or be universally required (untested).  

- **Checks C, D, F** (Direct settlement documents, Platform payment authorization, Onsite staff credentials) were **not inspected** in this trajectory.  
  - **Unresolved**: No data to determine applicability conditions.  

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** (from `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
- **Single example does not confirm universal rules** (e.g., check E may require `data_access: "personal"` **and** another attribute, but this is unresolved).  
- **Untested possibilities** (e.g., check C for `settlement_channel: "platform"`) remain unruled out.  

---

#### **Procedure for Future Applications**
1. **Inspect check E** if `data_access` is **personal**.  
2. **Inspect checks A and B** if entity identity or account ownership data is present (e.g., mismatched names/IDs).  
3. **Skip checks C, D, F** unless attributes like `settlement_channel`, `onsite_service`, or `supplier_tier` suggest relevance (e.g., `onsite_service: true` might trigger check F).  
4. **Submit report** with findings for all applicable checks. Use `request_changes` if any finding is **defective** (e.g., inconsistent terms in check E).  

---

#### **Caveats**
- **Check E’s rule** (data_access: personal → required) is **provisional** and requires validation with additional examples.  
- **Checks A and B** may be universally required or attribute-dependent; further data is needed.  
- **No assumptions** about checks C, D, F until more trajectories are analyzed.  

**Cited Trajectory**: R12 (steps 1–4).
