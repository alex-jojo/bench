---
name: multi-select-pr09-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Observed Conditions)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In trajectory **R20**, `settlement_channel: direct` triggered inspection of Check C, which was labeled as applicable (`reward: 1`).  
   - **Untested Possibility**: Whether Check C applies when `settlement_channel: platform` (no evidence in this case).  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In trajectory **R20**, `data_access: personal` triggered inspection of Check E, which was labeled as applicable (`reward: 1`).  
   - **Untested Possibility**: Whether Check E applies when `data_access: anonymous` or `none` (no evidence in this case).  

3. **Check A (Entity identity)**  
   - **Observation**: Inspected in trajectory **R20** (reward: 1), but no clear dependency on public attributes.  
   - **Possibility**: May be **always required** (no attributes observed to exclude it).  
   - **Unresolved**: No evidence to confirm or refute dependency on attributes.  

4. **Check B (Account ownership)**  
   - **Observation**: Inspected in trajectory **R20** (reward: 1), but no clear dependency on public attributes.  
   - **Possibility**: May be **always required** (no attributes observed to exclude it).  
   - **Unresolved**: No evidence to confirm or refute dependency on attributes.  

5. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In trajectory **R20**, `onsite_service: false` meant Check F was **not inspected** (no evidence of applicability).  
   - **Untested Possibility**: Whether Check F applies when `onsite_service: true` (no evidence in this case).  

6. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in trajectory **R20** (no evidence of applicability).  
   - **Possibility**: May apply when `settlement_channel: platform` (speculative, untested).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - If `settlement_channel: direct`, inspect **Check C**.  
   - If `data_access: personal`, inspect **Check E**.  
   - If `onsite_service: true`, inspect **Check F**.  
   - Always inspect **Check A** and **Check B** (no attribute dependency observed).  

2. **Submit report**:  
   - Include all applicable checks (with findings and evidence IDs).  
   - Use **`request_changes`** if any finding is defective (e.g., `account_owner_mismatch` in trajectory **R20**).  

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependencies observed; cannot confirm if they are always required or conditional.  
- **Check D**: No evidence of applicability in this case.  
- **Check F**: Only tested for `onsite_service: false` (no evidence for `true`).  

**Cite**: Trajectory **R20** (steps 1–5) for observed conditions.
