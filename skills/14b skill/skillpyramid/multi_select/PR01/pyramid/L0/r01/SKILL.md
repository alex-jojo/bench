---
name: multi-select-pr01-r01
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the observations from trajectory **R01**, the following rules govern check applicability:

1. **Check A (Entity identity)**  
   - **Observation**: Applicable (reward 1).  
   - **Evidence**: Applicant name matched credential name.  
   - **Unresolved**: No clear attribute dependency. Cannot confirm if always required or conditional on other factors (e.g., `supplier_tier` or `data_access`).  

2. **Check B (Account ownership)**  
   - **Observation**: Applicable (reward 1).  
   - **Evidence**: Applicant and account owner entity IDs matched.  
   - **Unresolved**: No attribute dependency identified. Cannot confirm if always required or conditional on factors like `data_access` or `supplier_tier`.  

3. **Check C (Direct settlement documents)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `settlement_channel` is **direct**.  
   - **Evidence**: `settlement_channel` was "direct" in this case.  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not applicable (reward 0).  
   - **Rule**: Required when `settlement_channel` is **platform**.  
   - **Evidence**: `settlement_channel` was "direct", so this check was not required.  

5. **Check E (Data processing terms)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `data_access` is **personal** or **anonymous**.  
   - **Evidence**: `data_access` was "personal", and terms were present.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applicable (reward 1).  
   - **Rule**: Required when `onsite_service` is **true**.  
   - **Evidence**: `onsite_service` was "true", and staff credentials were valid.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use `inspect` for checks tied to specific attributes (C, D, E, F).  
   - Example: If `settlement_channel` is "direct", inspect **C**; if `onsite_service` is "true", inspect **F**.  

2. **Handle unresolved checks (A, B)**:  
   - Always inspect **A** and **B** unless evidence rules them out.  
   - Example: In this case, both checks were applicable, but their conditions are not yet clear.  

3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C, E, F).  
   - If **A** or **B** are defective, use `request_changes` (e.g., if entity IDs mismatch in **B**).  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check B**: No attribute dependency confirmed.  
- **Check D**: Not applicable in this case, but requires further testing when `settlement_channel` is "platform".  

#### **Citations**
- Trajectory **R01**:  
  - Check C: Step 2 (reward 1), `settlement_channel` = "direct".  
  - Check F: Step 1 (reward 1), `onsite_service` = "true".  
  - Check E: Step 5 (reward 1), `data_access` = "personal".  
  - Check D: Step 6 (reward 0), `settlement_channel` = "direct".  

This skill preserves alternative explanations for unresolved checks and aligns with the policy of using attributes to determine applicability.
