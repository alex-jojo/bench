---
name: multi-select-pr12-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Each check applies based on the following conditions derived from the trajectory (R03) and public attributes:

1. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward=1) in this case.  
   - **Rule**: Likely always required, but insufficient evidence to confirm.  
   - **Unresolved**: No explicit attribute dependency identified; requires further testing.

2. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward=1) when `settlement_region` is **domestic** and `data_access` is **anonymous**.  
   - **Rule**: Likely required if **settlement_region = domestic** and/or **data_access ≠ none**.  
   - **Unresolved**: Unclear if both attributes are required or if either suffices.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Inapplicable (reward=0) when `settlement_channel` is **platform**.  
   - **Rule**: Required **only if settlement_channel = direct**.  
   - **Evidence**: Trajectory R03 (step 4) shows reward=0 for `platform`, confirming exclusion.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Applicable (reward=1) when `settlement_channel` is **platform**.  
   - **Rule**: Required **if settlement_channel = platform**.  
   - **Evidence**: Trajectory R03 (step 3) confirms applicability under `platform`.

5. **Check E (Data processing terms)**  
   - **Observation**: Applicable (reward=1) when `data_access` is **anonymous**.  
   - **Rule**: Required **if data_access ≠ none** (i.e., **anonymous** or **personal**).  
   - **Evidence**: Trajectory R03 (step 5) confirms applicability under `anonymous`.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Rule**: Likely required **if onsite_service = true**.  
   - **Unresolved**: No evidence in this case (onsite_service = false), but requires testing under `true`.

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attribute conditions**:  
   - Use `inspect` for checks whose conditions match the application's attributes (e.g., `C` if `settlement_channel = direct`, `D` if `platform`).  
   - Skip checks not triggered by the attributes (e.g., `C` for `platform`).  

2. **Submit report**:  
   - Include only checks with valid findings (e.g., `A`, `B`, `D`, `E` in R03).  
   - Use `submit_report` with findings and evidence IDs from successful inspections.  
   - Decision: **approve** if all applicable checks are consistent; **request_changes** if any defective material is found (e.g., inconsistent terms in `E`).

---

#### **Key Reservations**  
- **Check A** and **Check B** lack definitive attribute dependencies; further testing is needed.  
- **Check F** remains untested in this trajectory (onsite_service = false).  
- **No check is universally required**; applicability depends on specific attribute combinations.  

**Trajectory Reference**: R03 (steps 1–6).
