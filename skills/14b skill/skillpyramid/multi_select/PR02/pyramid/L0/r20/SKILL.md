---
name: multi-select-pr02-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R20**, the following rules for check applicability are inferred:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In **R20**, `settlement_channel` was "direct", and the inspection returned **reward 1** (applicable).  
   - **Evidence**: `observation.reward=1` for the first inspection of C in this episode.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In **R20**, `settlement_channel` was "direct", and the inspection returned **reward 0** (inapplicable).  
   - **Evidence**: `observation.reward=0` for the first inspection of D in this episode.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Observation**: In **R20**, `data_access` was "personal", and the inspection returned **reward 1** (applicable).  
   - **Evidence**: `observation.reward=1` for the first inspection of E in this episode.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In **R20**, `onsite_service` was "true", and the inspection returned **reward 1** (applicable).  
   - **Evidence**: `observation.reward=1` for the first inspection of F in this episode.

---

#### **Unresolved Conditions**
- **Check A (Entity identity)**:  
  - **Observation**: In **R20**, the inspection returned **reward 1** (applicable), but no attributes directly correlate with its applicability.  
  - **Unresolved**: No clear dependency on attributes (e.g., `supplier_tier`, `data_access`). Further data is needed to determine conditions.

- **Check B (Account ownership)**:  
  - **Observation**: In **R20**, the inspection returned **reward 1** (applicable), but no attributes directly correlate with its applicability.  
  - **Unresolved**: No clear dependency on attributes (e.g., `supplier_tier`, `data_access`). Further data is needed to determine conditions.

---

#### **Procedure for Future Applications**
1. **Identify Public Attributes**:  
   For a new application, extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

2. **Apply Rules**:  
   - **Check C**: If `settlement_channel` is **direct**, inspect.  
   - **Check D**: If `settlement_channel` is **platform**, inspect.  
   - **Check E**: If `data_access` is **personal**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  
   - **Check A/B**: Perform inspections, but note that their applicability rules are unresolved. Include them in the report if inspected, but their inclusion may require further validation.

3. **Submit Report**:  
   - Include **only applicable checks** (based on observed attributes and resolved rules).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is **defective** (e.g., `onsite_qualification_invalid`), submit `request_changes`. Otherwise, submit `approve`.

---

#### **Key Citations**
- **Check C**: Trajectory **R20**, step 3 (`reward=1`).  
- **Check D**: Trajectory **R20**, step 5 (`reward=0`).  
- **Check E**: Trajectory **R20**, step 4 (`reward=1`).  
- **Check F**: Trajectory **R20**, step 2 (`reward=1`).  

**Unresolved**: Check A and B lack attribute dependencies in the provided data.
