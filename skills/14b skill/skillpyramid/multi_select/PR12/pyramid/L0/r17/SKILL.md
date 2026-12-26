---
name: multi-select-pr12-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**

1. **Check A: Entity identity**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R17, `onsite_service: true` and the check was applicable (reward=1).  
   - **Unresolved**: No data on whether this rule holds when `onsite_service` is false.  

2. **Check B: Account ownership**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R17, `supplier_tier: premium` and the check was applicable (reward=1).  
   - **Unresolved**: No data on whether this rule holds for `standard` tier.  

3. **Check F: Onsite staff credentials**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R17, `onsite_service: true` and the check was applicable (reward=1).  
   - **Unresolved**: No data on whether this rule holds when `onsite_service` is false.  

4. **Checks C, D, E**  
   - **No observations** in R17. Applicability remains **unresolved**.  

---

#### **Procedure for Applying Rules**

1. **Inspect checks A, B, F** based on the public attributes:  
   - If `onsite_service: true`, inspect **A** and **F**.  
   - If `supplier_tier: premium`, inspect **B**.  

2. **Ignore checks C, D, E** unless additional evidence or rules are discovered.  

3. **Submit report** with findings for applicable checks. If any finding is **defective**, set `decision: request_changes`.  

---

#### **Evidence and Trajectory Citations**  
- **Check A**: Reward=1 in R17 (step 2), `onsite_service: true`.  
- **Check B**: Reward=1 in R17 (step 1), `supplier_tier: premium`.  
- **Check F**: Reward=1 in R17 (step 3), `onsite_service: true`.  

---

#### **Unresolved Cases**  
- **Check B**: No evidence for `supplier_tier: standard`.  
- **Checks C, D, E**: No observations in R17.  
- **Check A/F**: No evidence for `onsite_service: false`.  

> **Note**: These rules are provisional and require testing with additional trajectories to confirm.
