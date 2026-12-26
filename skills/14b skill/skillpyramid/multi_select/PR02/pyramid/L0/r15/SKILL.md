---
name: multi-select-pr02-r15
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Rules**
1. **Check C (Direct settlement documents)** is required when `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory R15, `settlement_channel` was "direct" and the check was applied successfully (reward 1).  
   - **Observation**: The check verifies document validity for direct payments, aligning with the channel attribute.

2. **Check F (Onsite staff credentials)** is required when `onsite_service` is **true**.  
   - **Evidence**: In trajectory R15, `onsite_service` was "true" and the check was applied successfully (reward 1).  
   - **Observation**: Onsite service necessitates staff credential verification, directly tied to this attribute.

---

#### **Unresolved Cases**
- **Check A (Entity identity)**:  
  - **Observation**: Applied in R15 (reward 1), but no attributes (e.g., `supplier_tier`, `data_access`) clearly trigger it.  
  - **Possibility**: May be universally required, but insufficient data to confirm.  
  - **Untested**: No evidence rules out dependency on attributes like `supplier_tier` or `data_access`.

- **Check B (Account ownership)**:  
  - **Observation**: Applied in R15 (reward 1), but attributes (`data_access` = "anonymous", `supplier_tier` = "premium") do not clearly correlate.  
  - **Possibility**: May depend on `data_access` (e.g., "personal") or `supplier_tier`, but unresolved.  
  - **Untested**: No evidence confirms or denies dependency on specific attributes.

- **Check D (Platform payment authorization)** and **Check E (Data processing terms)**:  
  - **Observation**: Not inspected in R15.  
  - **Possibility**: May depend on `settlement_channel` (e.g., "platform" for D) or `data_access` (e.g., "personal" for E), but untested.  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - Apply **Check C** if `settlement_channel` is "direct".  
   - Apply **Check F** if `onsite_service` is "true".  
2. **For unresolved checks**:  
   - Inspect **Check A**, **B**, **D**, and **E** regardless of attributes (as their triggers are unknown).  
3. **Report**:  
   - Include findings for all applicable checks (e.g., C and F in this case).  
   - Use `request_changes` if any finding is defective (e.g., B’s "account_owner_mismatch" in R15).  

---

#### **Caveats**
- **No single example proves universal rules** (e.g., Check C may not apply in all "direct" cases).  
- **Uninspected checks** (D, E) remain untested and should be evaluated in future trajectories.  
- **Material defects** (e.g., B’s mismatch) may still earn reward 1 but require `request_changes`.  

**Trajectory Reference**: R15 (steps 1–5).
