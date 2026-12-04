---
name: multi-select-pr10-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**

1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: In R03, `data_access: personal` triggered a successful inspection (reward 1) with consistent findings.  
   - **Unresolved**: No counterexamples yet.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In R03, `onsite_service: true` triggered a successful inspection (reward 1) with consistent findings.  
   - **Unresolved**: No counterexamples yet.  

3. **Check B (Account ownership)**  
   - **Possibly applies when**: `data_access` is **personal** and/or `supplier_tier` is **premium**.  
   - **Evidence**: In R03, `data_access: personal` and `supplier_tier: premium` triggered a successful inspection (reward 1).  
   - **Unresolved**: Need more data to confirm dependency on `supplier_tier` or `data_access` alone.  

4. **Check A (Entity identity)**  
   - **Unresolved**: No clear attribute dependency. Inspected in R03 but no attributes directly link to its applicability.  
   - **Observation**: Applied in R03 regardless of `supplier_tier` or other attributes.  

5. **Check C (Direct settlement documents)**  
   - **Unresolved**: Not inspected in R03.  
   - **Hypothesis**: May apply when `settlement_channel` is **direct**, but unconfirmed.  

6. **Check D (Platform payment authorization)**  
   - **Unresolved**: Not inspected in R03.  
   - **Hypothesis**: May apply when `settlement_channel` is **platform**, but unconfirmed.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - **Always inspect** `E` if `data_access: personal`.  
   - **Always inspect** `F` if `onsite_service: true`.  
   - **Inspect** `B` if `data_access: personal` (and possibly `supplier_tier: premium`).  
   - **Inspect** `A` if no other rules override it (unresolved).  
   - **Do not inspect** `C` or `D` unless `settlement_channel` is **direct** or **platform**, respectively (unconfirmed).  

2. **Report findings**:  
   - Include only checks with confirmed applicability (e.g., `E`, `F`).  
   - If `A` or `B` are inspected, include their findings and evidence IDs.  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `A` in R03).  

3. **Unresolved cases**:  
   - **Check C/D**: No evidence yet; avoid assumptions.  
   - **Check A/B**: Need more data to confirm attribute dependencies.  

---

#### **Citations**  
- **Check E**: Trajectory R03, step 3 (reward 1).  
- **Check F**: Trajectory R03, step 4 (reward 1).  
- **Check B**: Trajectory R03, step 2 (reward 1).  
- **Check A**: Trajectory R03, step 2 (reward 1, but no attribute link).  

**Note**: This skill is provisional. Additional trajectories are needed to confirm rules for checks A, B, C, and D.
