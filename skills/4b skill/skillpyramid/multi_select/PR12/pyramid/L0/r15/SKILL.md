---
name: multi-select-pr12-r15
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In the trajectory, the supplier is premium, and Check A was applicable (rewarded).  
   - **Unresolved**: No evidence for non-premium tiers.  

2. **Check B (Account Ownership)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: The supplier has `onsite_service: true`, and Check B was applicable (rewarded).  
   - **Unresolved**: No evidence for `onsite_service: false`.  

3. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **anonymous**.  
   - **Observation**: The supplier has `data_access: anonymous`, and Check E was applicable (rewarded).  
   - **Unresolved**: No evidence for `data_access: personal` or `none`.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: The supplier has `onsite_service: true`, and Check F was applicable (rewarded).  
   - **Unresolved**: No evidence for `onsite_service: false`.  

5. **Checks C (Direct Settlement Documents) and D (Platform Payment Authorization)**  
   - **Applies when**: No clear public attributes link these checks to the five defined attributes.  
   - **Observation**: Not inspected in the trajectory.  

---

#### **Untested Possibilities vs. Evidence-Ruled Out**  
- **Untested**:  
  - **Check C** may apply if `settlement_region` is **overseas** (as in the trajectory), but no evidence confirms this.  
  - **Check D** may apply if `settlement_channel` is **platform** (as in the trajectory), but no evidence confirms this.  

- **Evidence-Ruled Out**:  
  - **Check C** is not required if `settlement_region` is **domestic** (not observed in the trajectory).  
  - **Check D** is not required if `settlement_channel` is **direct** (not observed in the trajectory).  

---

#### **Key Inferences**  
- **Check A, B, E, F** are always required for the given attributes in the trajectory.  
- **Checks C and D** are not triggered by the observed attributes.  
- **Policy Consistency**: The fixed rules apply regardless of IDs or material quality, as confirmed by the trajectory.  

#### **Procedure for New Applications**  
1. **Check A**: If `supplier_tier` is **premium**, inspect.  
2. **Check B**: If `onsite_service` is **true**, inspect.  
3. **Check E**: If `data_access` is **anonymous**, inspect.  
4. **Check F**: If `onsite_service` is **true**, inspect.  
5. **Check C/D**: Only inspect if `settlement_region`/`settlement_channel` match the observed conditions (e.g., overseas/platform).  

#### **Final Report Example**  
For the given application (P1):  
- **Checks**: A, B, E, F (all applicable).  
- **Findings**:  
  - A: Consistent (applicant name matches credential).  
  - B: Consistent (entity IDs match).  
  - E: Consistent (terms present).  
  - F: Invalid (qualification invalid).  
- **Decision**: `request_changes` (due to F’s defect).  

**Citation**: Trajectory `R15`, steps 1–4 (checks A, B, E, F).
