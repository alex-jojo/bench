---
name: multi-select-pr03-r02
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the provided trajectory **R02**, the following applicability rules are inferred for each check. Unresolved conditions are noted where insufficient data exists.

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (`reward: 1`).  
   - **Rule**: Likely **always required** regardless of attributes (no attributes explicitly linked).  
   - **Unresolved**: No other examples to confirm this.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied in this case (`reward: 1`).  
   - **Rule**: Likely **always required** (no attributes explicitly linked).  
   - **Unresolved**: No other examples to confirm this.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: **Not applicable** (`reward: 0`) because `settlement_channel` is **platform**.  
   - **Rule**: Required **only when** `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory R02, step 6 (`settlement_channel: platform` → `reward: 0`).  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applied in this case (`reward: 1`).  
   - **Rule**: Required **only when** `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R02, step 4 (`settlement_channel: platform` → `reward: 1`).  

5. **Check E (Data processing terms)**  
   - **Observation**: Applied in this case (`reward: 1`).  
   - **Rule**: Required **when** `data_access` is **anonymous** or **personal**.  
   - **Evidence**: Trajectory R02, step 1 (`data_access: anonymous` → `reward: 1`).  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: **Not applicable** (`reward: 0`) because `onsite_service` is **false**.  
   - **Rule**: Required **only when** `onsite_service` is **true**.  
   - **Evidence**: Trajectory R02, step 2 (`onsite_service: false` → `reward: 0`).  

---

#### **Procedure for Applying Rules**
1. **Review the application's public attributes**:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on the above rules:  
   - **Always apply A and B** (tentative).  
   - **Apply C** if `settlement_channel: direct`.  
   - **Apply D** if `settlement_channel: platform`.  
   - **Apply E** if `data_access: anonymous` or `personal`.  
   - **Apply F** if `onsite_service: true`.  

3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
   - Record `finding` and `evidence_id` from the tool response.  

4. **Submit a report** with:  
   - All applicable checks (with their findings and evidence IDs).  
   - Decision: `approve` if all findings are `consistent`; `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attributes explicitly tied to their applicability. Requires more data to confirm if they are always required or depend on other factors.  
- **Check E**: Confirmed for `data_access: anonymous`, but not tested for `data_access: personal`.  

---

#### **Example Application**
For the application in **R02** (`settlement_channel: platform`, `data_access: anonymous`, `onsite_service: false`):  
- **Applicable checks**: A, B, D, E.  
- **Report**: Include findings for A, B, D, E. Decision: `request_changes` due to B's `account_owner_mismatch`.  

**Cite**: Trajectory R02, steps 1–6.
