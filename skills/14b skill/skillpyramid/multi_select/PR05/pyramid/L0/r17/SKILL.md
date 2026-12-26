---
name: multi-select-pr05-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R17**
1. **Check D (Platform Payment Authorization)** applies **when `settlement_channel` is `platform`**.  
   - Confirmed in this case: `settlement_channel` = `platform` → Check D was inspected and rewarded (1).  
   - **Evidence**: Trajectory R17, step 2 (observation.reward = 1).

2. **Check B (Account Ownership)** was inspected but its applicability **cannot be tied to specific attributes** in this case.  
   - No attributes (e.g., `data_access`, `supplier_tier`) directly correlate with the check’s execution.  
   - **Unresolved**: Requires further data to determine if it is always required or conditional.

3. **Check A (Entity Identity)** was inspected and rewarded (1), but its applicability **cannot be tied to specific attributes** in this case.  
   - No attributes (e.g., `data_access`, `supplier_tier`) explicitly trigger it.  
   - **Unresolved**: May be always required or depend on attributes not observed here.

4. **Check C (Direct Settlement Documents)** is **not required** when `settlement_channel` is `platform`.  
   - Not inspected in this case (no reward or evidence).  
   - **Unresolved**: May be required when `settlement_channel` is `direct`.

5. **Check E (Data Processing Terms)** and **Check F (Onsite Staff Credentials)** were not inspected in this case.  
   - **Unresolved**: No evidence to confirm or rule out their applicability for `data_access` = `anonymous` or `onsite_service` = `false`.

---

#### **Procedure for Future Applications**
1. **Inspect Check D** if `settlement_channel` is `platform` (confirmed rule).  
2. **Inspect Check B and A** regardless of attributes (tentative, pending further data).  
3. **Skip Check C** if `settlement_channel` is `platform` (tentative, pending further data).  
4. **Inspect Check E** if `data_access` is `personal` (untested hypothesis).  
5. **Inspect Check F** if `onsite_service` is `true` (untested hypothesis).  

---

#### **Key Notes**
- **Confirmed Rule**: `settlement_channel` = `platform` → Check D applies.  
- **Unresolved Cases**: Rules for Checks A, B, C, E, F depend on unobserved conditions or require additional data.  
- **No Always/Never Rules**: A single example (R17) cannot establish universal applicability.  
- **Report Decision**: If any applicable check (e.g., Check B) has a defective finding (e.g., `account_owner_mismatch`), submit `request_changes`.  

**Cite**: Trajectory R17 (steps 1–4) for confirmed and untested conditions.
