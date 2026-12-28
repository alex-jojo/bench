---
name: multi-select-pr04-r15
description: |
  Skill: Supplier Application Review Applicability Rules
---

### Skill: Supplier Application Review Applicability Rules  
**Context**: Based on the trajectory **R15**, the following rules are inferred for check applicability, derived from the first successful inspections and their rewards. Unresolved cases are noted.  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: First successful inspection (step 3) confirmed consistency. Reward = 1.  
- **Public Attributes**: Not tied to specific attributes (e.g., supplier_tier, data_access).  
- **Unresolved**: No evidence rules out applicability.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: First successful inspection (step 2) confirmed consistency. Reward = 1.  
- **Public Attributes**: Not tied to specific attributes (e.g., settlement_region, onsite_service).  
- **Unresolved**: No evidence rules out applicability.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel = direct**.  
- **Evidence**: First successful inspection (step 4) confirmed consistency. Reward = 1.  
- **Public Attributes**: **settlement_channel** (direct) is a key condition.  
- **Untested Possibility**: If **settlement_channel = platform**, this check may not apply.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Unresolved.  
- **Evidence**: No inspections in this trajectory.  
- **Public Attributes**: Likely tied to **settlement_channel** (platform), but no data to confirm.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access = personal**.  
- **Evidence**: First successful inspection (step 1) confirmed consistency. Reward = 1.  
- **Public Attributes**: **data_access** (personal) is a key condition.  
- **Untested Possibility**: If **data_access = anonymous**, this check may not apply.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Unresolved.  
- **Evidence**: No inspections in this trajectory.  
- **Public Attributes**: Likely tied to **onsite_service** (true/false), but no data to confirm.  

---

### **Procedure for Applying Rules**  
1. **Inspect all checks** (A–F) in any order.  
2. For each check, use `inspect(application_id, check_id)` to retrieve findings and evidence.  
3. **Include only applicable checks** in the report, based on the above rules.  
4. **Submit the report** with findings, evidence IDs, and decision (`approve` or `request_changes`).  
5. **Final decision**: `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

---

### **Unresolved Cases**  
- **Check D**: No evidence from this trajectory to determine applicability.  
- **Check F**: No evidence from this trajectory to determine applicability.  

---

### **Key Policy Notes**  
- Each check depends on **at most two public attributes** (e.g., `settlement_channel` and `data_access`).  
- **Repeated inspections** (e.g., step 4 for Check C) do not confirm inapplicability; rewards are retrospective.  
- **Defective material** (e.g., inconsistent findings) can still earn process rewards.  

**Trajectory ID**: R15, Step 4 (Check C), Step 2 (Check B), Step 3 (Check A), Step 1 (Check E).  
**Final Decision**: `approve` (all applicable checks found consistent).
