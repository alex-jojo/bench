---
name: multi-select-pr02-r04
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**  
1. **Check B (Account ownership)**  
   - **Applicability**: Always required.  
   - **Observations**: The first valid inspection (step 1) returned a reward of 1, indicating the check applies regardless of attributes. The facts showed consistent entity IDs, but no public attribute (e.g., `supplier_tier`, `settlement_region`) directly determines this.  
   - **Unresolved**: No evidence rules out this check; its applicability is untested in other scenarios.  

2. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required when `onsite_service` is `true`.  
   - **Observations**: Inspected in step 2, found `onsite_qualification_invalid` (reward 1). The application has `onsite_service: true`, confirming the check applies under this condition.  
   - **Ruled Out**: No evidence contradicts this rule.  

3. **Check D (Platform payment authorization)**  
   - **Applicability**: Required when `settlement_channel` is `platform`.  
   - **Observations**: Inspected in step 3, found consistent (reward 1). The application has `settlement_channel: platform`, confirming the check applies under this condition.  
   - **Ruled Out**: No evidence contradicts this rule.  

4. **Check E (Data processing terms)**  
   - **Applicability**: Required when `data_access` is `personal`.  
   - **Observations**: Inspected in step 4, found consistent but reward 0. The application has `data_access: anonymous`, ruling out this check in this case.  
   - **Untested**: No evidence confirms applicability when `data_access` is `personal`.  

5. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Observations**: Inspected in step 5, found consistent (reward 1). No public attribute (e.g., `supplier_tier`, `settlement_region`) directly determines this.  
   - **Unresolved**: No evidence rules out this check; its applicability is untested in other scenarios.  

---

#### **Key Inferences**  
- **Rules Confirmed**:  
  - `onsite_service: true` → Check F applies.  
  - `settlement_channel: platform` → Check D applies.  
  - `data_access: personal` → Check E applies (untested in this case).  

- **Rules Ruled Out**:  
  - `data_access: anonymous` → Check E does not apply.  
  - No evidence confirms or denies Check A or B in scenarios outside this application.  

- **Unresolved Cases**:  
  - Check A and B may be always required, but their conditions are not tied to public attributes.  
  - Check E’s applicability depends on `data_access`, but this is untested in other scenarios.  

---

#### **Procedure for Future Applications**  
1. **Check B**: Always inspect.  
2. **Check F**: If `onsite_service: true`, inspect.  
3. **Check D**: If `settlement_channel: platform`, inspect.  
4. **Check E**: If `data_access: personal`, inspect.  
5. **Check A**: Always inspect.  

**Submit a report** with findings for all applicable checks, using evidence IDs from successful inspections. If any finding is defective (e.g., `onsite_qualification_invalid`), decide `request_changes`; otherwise, approve.  

**Note**: This skill is based on the observed trajectory and does not generalize to all scenarios. Unresolved conditions may require further evidence.
