---
name: multi-select-pr11-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R09)**

1. **Check A (Entity identity)**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R09, `supplier_tier` was **premium**, and the check was applicable (reward = 1). No other attributes directly linked to this check in the example.  
   - **Unresolved:** No data on whether this applies to **standard** tier.  

2. **Check B (Account ownership)**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In R09, `supplier_tier` was **premium**, and the check was applicable (reward = 1). No other attributes directly linked to this check in the example.  
   - **Unresolved:** No data on whether this applies to **standard** tier.  

3. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** Not inspected in R09 (no reward or evidence). However, the check name implies relevance to **direct** settlements.  
   - **Unresolved:** No direct evidence from this trajectory.  

4. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Observation:** In R09, `settlement_channel` was **direct**, and the check was **not applicable** (reward = 0). This suggests the check is only required for **platform** channels.  
   - **Unresolved:** No evidence for **direct** channel applicability.  

5. **Check E (Data processing terms)**  
   - **Applies when:** `data_access` is **anonymous** or **personal** (i.e., not **none**).  
   - **Observation:** In R09, `data_access` was **anonymous**, and the check was applicable (reward = 1). The terms were present in the evidence.  
   - **Unresolved:** No data on **none** or **personal** access scenarios.  

6. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R09, `onsite_service` was **false**, and the check was **not inspected**. This implies the check may only be required when `onsite_service` is **true**.  
   - **Unresolved:** No evidence for **true** values of `onsite_service`.  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - For **premium** tier, inspect **A** and **B**.  
   - For **direct** settlement channel, inspect **C**.  
   - For **platform** settlement channel, inspect **D**.  
   - For **non-none** data access (i.e., **anonymous** or **personal**), inspect **E**.  
   - For **true** onsite service, inspect **F**.  

2. **Submit report:**  
   - Include only checks that were **successfully inspected** (with `reward = 1` or `reward = 0` for defective material).  
   - Use `request_changes` if any finding is **defective** (e.g., inconsistent terms in **E**).  

---

### **Unresolved Cases**
- **Check A/B:** No data for **standard** tier.  
- **Check C:** No evidence for **direct** channel.  
- **Check F:** No evidence for **true** onsite service.  

**Note:** These rules are provisional. Additional trajectories are needed to confirm or refine them.
