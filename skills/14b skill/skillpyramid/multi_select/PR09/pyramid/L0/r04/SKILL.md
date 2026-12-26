---
name: multi-select-pr09-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R04)**
1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R04, `onsite_service: true` → Check F was applicable (reward 1).  
   - **Untested Possibility:** May also apply if `data_access` is not "none" (e.g., anonymous/personal).  
   - **Evidence Rules Out:** Not required when `onsite_service: false`.  

2. **Check C (Direct Settlement Documents)**  
   - **Does not apply when:** `settlement_region` is **overseas** and `settlement_channel` is **direct**.  
   - **Observation:** In R04, `settlement_region: overseas`, `settlement_channel: direct` → Check C was inapplicable (reward 0).  
   - **Untested Possibility:** May apply if `settlement_region: domestic` and `settlement_channel: direct`.  
   - **Evidence Rules Out:** Not required for overseas direct settlements.  

3. **Check A (Entity Identity)**  
   - **Applies regardless of attributes** (no dependency observed).  
   - **Observation:** In R04, Check A was applicable (reward 1) even with `data_access: none`.  
   - **Untested Possibility:** May depend on `supplier_tier` or `data_access` in other contexts.  
   - **Evidence Rules Out:** No conditions observed to exclude its applicability.  

4. **Check B (Account Ownership)**  
   - **Applies when:** `onsite_service` is **true** (tentative inference).  
   - **Observation:** In R04, `onsite_service: true` → Check B was applicable (reward 1).  
   - **Untested Possibility:** May depend on `data_access` or `supplier_tier`.  
   - **Evidence Rules Out:** Not required when `onsite_service: false`.  

5. **Checks D and E**  
   - **No observations** in this trajectory.  
   - **Untested Possibility:** May depend on `data_access` (e.g., Check E for personal data) or `settlement_channel` (e.g., Check D for platform payments).  

---

#### **Procedure for Applying Rules**
1. **Inspect all checks** based on observed conditions:  
   - If `onsite_service: true`, inspect **F** and **B**.  
   - If `settlement_channel: direct`, inspect **C** only if `settlement_region: domestic`.  
   - Always inspect **A** (no dependency).  
   - Inspect **D** if `settlement_channel: platform`.  
   - Inspect **E** if `data_access: anonymous` or `personal`.  

2. **Submit Report:**  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., Check A’s `subject_identity_mismatch`).  

---

#### **Unresolved Cases**
- **Check B** and **Check C** require further data to confirm dependencies.  
- **Check D** and **Check E** are untested in this trajectory.  
- **Check A** may have hidden dependencies (e.g., `data_access` or `supplier_tier`).  

**Cite:** Trajectory R04, steps 1–5.
