---
name: multi-select-pr04-r10
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
**Checks A, B, and E are always required. Checks C, D, and F are never required.**  

#### **Applicability Rules**  
1. **Check A (Entity Identity):**  
   - **Applies** regardless of attributes.  
   - **Evidence:** Reward of 1 for first valid inspection (step 2), indicating applicability.  
   - **Reason:** The check is always required, as its reward was 1, and no attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) directly influence its applicability.  

2. **Check B (Account Ownership):**  
   - **Applies** regardless of attributes.  
   - **Evidence:** Reward of 1 for first valid inspection (step 6), indicating applicability.  
   - **Reason:** The check is always required, as its reward was 1, and no attributes influence its applicability.  

3. **Check E (Data Processing Terms):**  
   - **Applies** when `data_access` is **anonymous** and `supplier_tier` is **standard**.  
   - **Evidence:** Reward of 1 for first valid inspection (step 4), indicating applicability.  
   - **Reason:** The check depends on `data_access` (anonymous) and `supplier_tier` (standard), both of which are present in the application.  

4. **Checks C, D, F:**  
   - **Do not apply** in this case.  
   - **Evidence:** Rewards of 0 for first valid inspections (steps 1, 3, 5), indicating inapplicability.  
   - **Reason:**  
     - **Check C (Direct Settlement Documents):** `settlement_channel` is **platform**, not **direct**, so the check is irrelevant.  
     - **Check D (Platform Payment Authorization):** `data_access` is **anonymous**, not **personal**, so the check is not required.  
     - **Check F (Onsite Staff Credentials):** `onsite_service` is **false**, so the check is irrelevant.  

#### **Unresolved Cases**  
- **Check C:** Could apply if `settlement_channel` is **direct** and `data_access` is **personal**. However, in this case, the check was not required.  
- **Check D:** Could apply if `settlement_channel` is **platform** and `data_access` is **personal**. However, in this case, `data_access` is **anonymous**, so the check is not required.  
- **Check F:** Could apply if `onsite_service` is **true**. However, in this case, `onsite_service` is **false**, so the check is not required.  

#### **Procedure for Applying Rules**  
1. **Check A:** Always required. Inspect first.  
2. **Check B:** Always required. Inspect second.  
3. **Check E:** Required if `data_access` is **anonymous** and `supplier_tier` is **standard**. Inspect third.  
4. **Checks C, D, F:** Skip unless attributes explicitly match (e.g., `settlement_channel` is **direct**, `data_access` is **personal**, or `onsite_service` is **true**).  

#### **Submit Report**  
Include **checks A, B, and E** in the report if their findings are consistent. If any finding is defective (e.g., inconsistent), use `request_changes`.  

**Example Report:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```  

**Citations:**  
- Trajectory `R10`, step 2 (Check A), reward 1.  
- Trajectory `R10`, step 6 (Check B), reward 1.  
- Trajectory `R10`, step 4 (Check E), reward 1.  
- Trajectory `R10`, step 1 (Check C), reward 0.  
- Trajectory `R10`, step 3 (Check D), reward 0.  
- Trajectory `R10`, step 5 (Check F), reward 0.
