---
name: multi-select-pr05-r15
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R15**
Based on the successful inspection of checks A, B, C, and F in trajectory R15, the following provisional rules are inferred:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: In R15, `settlement_channel: direct` triggered inspection of Check C, which returned `reward: 1` (applicable).  
   - **Untested**: Whether `settlement_channel: platform` would require Check C (not observed here).

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **standard**.  
   - **Evidence**: In R15, `supplier_tier: standard` triggered inspection of Check B, which returned `reward: 1` (applicable).  
   - **Untested**: Whether `supplier_tier: premium` would require Check B (no data).

3. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **anonymous** or **personal** (not `none`).  
   - **Evidence**: In R15, `data_access: anonymous` triggered inspection of Check A, which returned `reward: 1` (applicable).  
   - **Untested**: Whether `data_access: none` would exclude Check A (no data).

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In R15, `onsite_service: true` triggered inspection of Check F, which returned `reward: 1` (applicable).  
   - **Untested**: Whether `onsite_service: false` would exclude Check F (no data).

---

#### **Unobserved Checks (D and E)**  
- **Check D (Platform payment authorization)**:  
  - **Untested**: Not inspected in R15 (likely because `settlement_channel: direct` did not trigger it).  
  - **Hypothesis**: May apply when `settlement_channel: platform` (but unconfirmed).  

- **Check E (Data processing terms)**:  
  - **Untested**: Not inspected in R15.  
  - **Hypothesis**: May apply when `data_access: personal` (requires further data).

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (e.g., Check C depends on `settlement_channel`, Check F on `onsite_service`).  
- **No attribute combinations** (e.g., `settlement_region` + `supplier_tier`) were observed to trigger checks in this trajectory.  
- **Material validity** (e.g., defective documents) does **not** override applicability rules (a defective check can still be applicable).

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the observed rules:  
   - If `settlement_channel: direct`, inspect **Check C**.  
   - If `supplier_tier: standard`, inspect **Check B**.  
   - If `data_access: anonymous` or `personal`, inspect **Check A**.  
   - If `onsite_service: true`, inspect **Check F**.  
2. **Ignore checks** D and E unless `settlement_channel: platform` or `data_access: personal` (requires further validation).  
3. **Submit report** with only applicable checks and their findings/evidence IDs.  
4. **Decision**:  
   - `approve` if all applicable checks are `consistent`.  
   - `request_changes` if any applicable check is `defective`.  

---

#### **Reservations**
- **Unresolved cases**:  
  - Whether `supplier_tier: premium` excludes Check B.  
  - Whether `data_access: none` excludes Check A.  
  - Whether `settlement_channel: platform` triggers Check D.  
- **No evidence** of interactions between attributes (e.g., `settlement_region` + `data_access`).  

**Cite**: Trajectory R15 (steps 1–4) for observed applicability.
