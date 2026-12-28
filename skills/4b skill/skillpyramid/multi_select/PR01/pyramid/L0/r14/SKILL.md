---
name: multi-select-pr01-r14
description: |
  Provisional Skill: Supplier Application Review Policy Inference
---

### Provisional Skill: Supplier Application Review Policy Inference  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier` is **premium** and `onsite_service` is **true**.  
   - **Evidence**: Trajectory `R14`, step 1 (reward 1). The check was applied and found consistent, indicating it is always required when the supplier is in the premium tier and provides onsite services.  

2. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: Trajectory `R14`, step 2 (reward 1). The check was applied and found consistent, confirming it is required for onsite services.  

3. **Check D (Platform Payment Authorization)**  
   - **Not applicable when**: `settlement_channel` is **direct**.  
   - **Evidence**: Trajectory `R14`, step 3 (reward 0). The check was inspected but found inapplicable, aligning with the condition that platform payments are not required for direct settlements.  

4. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: No evidence in this trajectory. The check was not inspected, and its applicability depends on untested conditions (e.g., `settlement_region` and `settlement_channel`).  

5. **Check E (Data Processing Terms)**  
   - **Unresolved**: No evidence in this trajectory. The check was not inspected, and its applicability depends on untested conditions (e.g., `data_access`).  

---

#### **Un-tested Possibilities**  
- **Check C**: May apply when `settlement_region` is **domestic** and `settlement_channel` is **direct** (as in this case). However, the trajectory does not provide evidence to confirm this.  
- **Check E**: May apply when `data_access` is **personal** (not **none**, as in this case). The trajectory does not test this condition.  

---

#### **Evidence Rules Out**  
- **Check D**: Not required when `settlement_channel` is **direct** (as in this case). The reward of 0 for this check confirms it is inapplicable under these conditions.  

---

#### **Alternative Explanations**  
- **Check A**: Could also be based on `supplier_tier` alone (premium), but the trajectory links it to `onsite_service` (true) for applicability.  
- **Check F**: Could be based on `onsite_service` (true) or `supplier_tier` (premium), but the trajectory confirms it is tied to onsite services.  

---

#### **Procedure for Applying Rules**  
1. **Check A**: Inspect if `supplier_tier` is **premium** and `onsite_service` is **true**.  
2. **Check F**: Inspect if `onsite_service` is **true**.  
3. **Check D**: Skip if `settlement_channel` is **direct**.  
4. **Check C/E**: Inspect only if untested conditions (e.g., `settlement_region`, `data_access`) are met.  

---

#### **Report Submission**  
- **Include**: Checks A and F (consistent findings).  
- **Decision**: `approve` (no defects found in inspected checks).  
- **Exclude**: Checks C, D, E (untested or inapplicable).  

**Cited Trajectory**: `R14`, steps 1–4.  
**Unresolved Cases**: Checks C, E, and Check D in non-direct settlement scenarios.
