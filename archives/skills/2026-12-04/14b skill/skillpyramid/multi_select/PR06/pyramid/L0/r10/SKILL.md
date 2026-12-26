---
name: multi-select-pr06-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R10, `settlement_channel` was "direct", and the inspection for **C** was rewarded (1), confirming applicability.  
   - **Evidence**: `observation.reward = 1` for check C in R10 (step 1).  

2. **Checks A (Entity identity) and B (Account ownership)**  
   - **Unresolved conditions**: No explicit attribute dependencies are confirmed.  
   - **Observation**: Both checks A and B were rewarded (1) in R10, but their applicability may depend on attributes not fully captured by the public profile (e.g., presence of credentials or entity IDs).  
   - **Unresolved**: Requires further data to determine if these checks are always required or tied to other attributes (e.g., `supplier_name`, `account_owner_entity_id`).  

3. **Checks D, E, F**  
   - **Not applicable in R10**:  
     - **D (Platform payment authorization)**: `settlement_channel` was "direct", not "platform".  
     - **E (Data processing terms)**: `data_access` was "none", which may exempt this check.  
     - **F (Onsite staff credentials)**: `onsite_service` was `false`, likely rendering this check inapplicable.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - **Check C**: Always inspect if `settlement_channel` is "direct".  
   - **Check A/B**: Inspect unconditionally (for now, due to unresolved conditions).  
   - **Check D/E/F**: Skip unless attributes indicate applicability (e.g., `settlement_channel = platform`, `data_access = personal`, `onsite_service = true`).  

2. **Report submission**:  
   - Include **only** checks with confirmed applicability (e.g., C in R10).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute-based rule is confirmed. Current data shows they are applicable in R10, but their dependency on attributes (e.g., `supplier_name`, `account_owner_entity_id`) remains unverified.  
- **Check E**: `data_access = none` may exempt it, but this requires confirmation from additional trajectories.  

---

#### **Citations**
- **Trajectory R10**:  
  - Check C: `settlement_channel = direct` → rewarded (1) (step 1).  
  - Checks A/B: Inspected and rewarded (1) (steps 2–3), but no attribute dependencies inferred.  

--- 

This skill is provisional and requires further data to resolve ambiguities in checks A/B and E.
