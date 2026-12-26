---
name: multi-select-pr12-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R11)**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In R11, `data_access: personal` triggered inspection of E, which found "consistent" terms. Reward: 1.  
   - **Untested**: Whether `data_access: anonymous` or `none` requires E.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R11, `onsite_service: true` triggered inspection of F, which found "onsite_qualification_invalid". Reward: 1.  
   - **Untested**: Whether `onsite_service: false` excludes F.  

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel` is **platform**.  
   - **Observation**: In R11, `settlement_channel: platform` omitted inspection of C. No reward recorded for C.  
   - **Untested**: Whether `settlement_channel: direct` requires C.  

4. **Check D (Platform payment authorization)**  
   - **Untested**: No inspection of D in R11, though `settlement_channel: platform` might imply relevance.  
   - **Evidence**: Absence of D inspection in this case does not rule out its applicability under other conditions.  

5. **Check A (Entity identity)**  
   - **Untested**: No rule inferred. Applied in R11, but no attribute correlation identified.  
   - **Observation**: Inspected successfully (reward: 1), but no attribute condition linked.  

6. **Check B (Account ownership)**  
   - **Untested**: No rule inferred. Applied in R11, but no attribute correlation identified.  
   - **Observation**: Inspected successfully (reward: 1), but no attribute condition linked.  

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - If `data_access: personal`, inspect **E**.  
   - If `onsite_service: true`, inspect **F**.  
   - If `settlement_channel: direct`, inspect **C** (not tested in R11).  
   - If `settlement_channel: platform`, inspect **D** (not tested in R11).  
   - Inspect **A** and **B** unconditionally (no attribute rules inferred yet).  

2. **Submit report**:  
   - Include findings for all applicable checks (e.g., E, F in R11).  
   - Use `request_changes` if any finding is defective (e.g., F in R11).  

3. **Reserve calls**:  
   - Prioritize checks with inferred rules (E, F) first.  
   - Use remaining calls for untested checks (C, D, A, B) if budget allows.  

---

#### **Unresolved Cases**
- **Check A/B**: No attribute correlation identified. Requires more data.  
- **Check C/D**: Only one example provided; cannot confirm rules.  
- **Check D**: `settlement_channel: platform` may require D, but untested.  

**Cite**: Trajectory R11, steps 1–5.
