---
name: multi-select-pr03-r11
description: |
  Provisional Skill: Applicability Rules for Supplier Checks
---

### Provisional Skill: Applicability Rules for Supplier Checks  
Based on the trajectory **R11**, the following rules govern the applicability of checks for the supplier application **P1**. Each check depends on at most two public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was inspected (step 5) and found consistent. The supplier’s name (**S1**) matched the credential name (**S1**), but no attributes (e.g., data_access, supplier_tier) directly influence this check.  
- **Unresolved**: A single example cannot confirm this is always required.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: The check was inspected (step 1) and found consistent. The account owner’s entity ID (**U1**) matched the applicant’s. No attributes (e.g., settlement_region) are explicitly tied to this check.  
- **Unresolved**: No evidence rules out this being conditional on other attributes.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel = "direct"**.  
- **Evidence**: The check was inspected (step 4) and found consistent. The **settlement_channel** is **"direct"**, triggering the check.  
- **Untested Possibility**: If **settlement_channel = "platform"**, this check would not apply.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when **data_access = "personal"**.  
- **Evidence**: The check was inspected (step 2) and found consistent. The **data_access** is **"personal"**, satisfying the condition.  
- **Untested Possibility**: If **data_access = "anonymous"**, this check might not apply.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service = true**.  
- **Evidence**: The check was inspected (step 3) and found invalid. The **onsite_service** is **true**, triggering the check.  
- **Untested Possibility**: If **onsite_service = false**, this check would not apply.  

---

### Key Distinguishing Observations  
- **Tested**:  
  - **Check C** applies when **settlement_channel = "direct"** (confirmed by trajectory).  
  - **Check E** applies when **data_access = "personal"** (confirmed by trajectory).  
  - **Check F** applies when **onsite_service = true** (confirmed by trajectory).  
- **Untested**:  
  - **Check A** and **Check B** may be always required, but no evidence rules this out definitively.  
  - **Check E** might not apply if **data_access = "anonymous"**, but this scenario is not observed.  

---

### Final Report Procedure  
For a new application, inspect all checks based on the following rules:  
- **A**: Always required.  
- **B**: Always required.  
- **C**: If **settlement_channel = "direct"**.  
- **E**: If **data_access = "personal"**.  
- **F**: If **onsite_service = true**.  

Submit findings and evidence IDs as per the trajectory, with **decision = "request_changes"** if any check fails (e.g., **Check F** in this case). Preserve alternative explanations for untested attributes (e.g., **Check A** or **Check B**).  

**Trajectory ID**: R11, **Step 5–6** (Check A–F) and **Submit Report**.
