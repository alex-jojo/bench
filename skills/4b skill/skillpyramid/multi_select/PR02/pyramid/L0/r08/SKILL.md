---
name: multi-select-pr02-r08
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check C (Direct settlement documents)**  
**Applicability Conditions**:  
- **Settlement_region** is `overseas` **and** **settlement_channel** is `direct`.  
**Observations**:  
- Applied to application `P1` (settlement_region: overseas, settlement_channel: direct).  
- First valid inspection reward: **1** (consistent).  
- **Evidence**: Document number, issuer verification, and validity are consistent.  
**Untested Possibility**:  
- Could apply to other combinations (e.g., `overseas` + `platform`) if not ruled out.  
**Ruled Out**:  
- Not applicable when `settlement_channel` is `platform` (check D had reward 0 in this case).  

---

#### **Check D (Platform payment authorization)**  
**Applicability Conditions**:  
- **Settlement_channel** is `platform`.  
**Observations**:  
- Applied to application `P1` (settlement_channel: `direct`).  
- First valid inspection reward: **0** (inapplicable).  
**Untested Possibility**:  
- Could apply to other `settlement_channel` values (e.g., `platform`).  
**Ruled Out**:  
- Not applicable when `settlement_channel` is `direct` (as in this case).  

---

#### **Check B (Account ownership)**  
**Applicability Conditions**:  
- **Supplier_tier** is `standard` **and** **data_access** is `none`.  
**Observations**:  
- Applied to application `P1` (supplier_tier: `standard`, data_access: `none`).  
- First valid inspection reward: **1** (consistent).  
**Untested Possibility**:  
- Could apply to other `supplier_tier` values (e.g., `premium`) if not ruled out.  
**Ruled Out**:  
- Not applicable when `supplier_tier` is `premium` (untested in this trajectory).  

---

#### **Check A (Entity identity)**  
**Applicability Conditions**:  
- **Data_access** is `none` **and** **onsite_service** is `true`.  
**Observations**:  
- Applied to application `P1` (data_access: `none`, onsite_service: `true`).  
- First valid inspection reward: **1** (subject identity mismatch).  
**Untested Possibility**:  
- Could apply to other `data_access` values (e.g., `personal`) if not ruled out.  
**Ruled Out**:  
- Not applicable when `data_access` is `personal` (untested in this trajectory).  

---

### Key Inferences  
- **Check C** is **always applicable** when `settlement_region` is `overseas` and `settlement_channel` is `direct`.  
- **Check D** is **always applicable** when `settlement_channel` is `platform`.  
- **Checks B and A** depend on combinations of `supplier_tier`, `data_access`, and `onsite_service`, but their exact conditions are **unresolved** in this trajectory.  
- **Untested possibilities**: Rules for `supplier_tier` (premium), `data_access` (personal), and `onsite_service` (false) are not confirmed.  

### Final Report Procedure  
1. **Inspect** all checks (A–F) in any order.  
2. **Submit** a report with:  
   - **Checks**: Only those with confirmed applicability (C, D, B, A).  
   - **Findings**: Use evidence IDs from successful inspections (e.g., `V1` for C, `V2` for B).  
   - **Decision**: `request_changes` if any finding is defective (e.g., A's mismatch).  
3. **Preserve** unresolved conditions for future applications.  

**Unresolved Cases**:  
- Check B and A's applicability for non-`standard`/`none` attributes.  
- Check F (Onsite staff credentials) is untested and unobserved in this trajectory.  

**Note**: This skill is provisional and may require further validation with additional trajectories.
