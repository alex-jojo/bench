---
name: multi-select-pr01-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Established Applicability Rules from Trajectory R11**

1. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **personal**  
   - **Observation**: In R11, `data_access: personal` triggered Check A. The mismatch in names (`S1` vs `S2`) was inspected, earning reward `1`.  
   - **Unresolved**: No evidence for other conditions (e.g., `onsite_service`, `supplier_tier`).  

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier` is **premium**  
   - **Observation**: In R11, `supplier_tier: premium` triggered Check B. The entity IDs matched (`U1` vs `U1`), earning reward `1`.  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region`, `data_access`).  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**  
   - **Observation**: In R11, `data_access: personal` triggered Check E. All required terms were present, earning reward `1`.  
   - **Unresolved**: No evidence for other conditions (e.g., `onsite_service`, `settlement_channel`).  

---

**Untested Possibilities**  
- **Check C (Direct settlement documents)**: No inspection in R11. Could depend on `settlement_region: domestic` or `settlement_channel: platform`, but unconfirmed.  
- **Check D (Platform payment authorization)**: No inspection in R11. May relate to `settlement_channel: platform`, but unconfirmed.  
- **Check F (Onsite staff credentials)**: No inspection in R11. May depend on `onsite_service: true`, but unconfirmed.  

---

**Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - For `data_access: personal`, inspect **A** and **E**.  
   - For `supplier_tier: premium`, inspect **B**.  
2. **Submit report**: Include only applicable checks (e.g., A, B, E in R11). Use findings and evidence IDs from inspections.  
3. **Decision**: Use `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

**Caveats**:  
- A single example (R11) cannot confirm universal rules.  
- Uninspected checks (C, D, F) may require additional conditions not observed here.  
- Always verify attributes against the application profile before inspecting.  

**Cited Evidence**:  
- Trajectory R11, steps 1–3 (checks B, E, A), step 4 (report submission).  
- Reward `1` confirms applicability for A, B, E in this case.
