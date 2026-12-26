---
name: multi-select-pr02-r13
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from Observations**
Based on the single recorded trajectory (R13), the following provisional rules are established for check applicability. These rules are **conditional on the observed attributes** in this instance and **do not generalize beyond** the provided evidence. Alternative explanations remain possible.

---

#### **Check A: Entity Identity**
- **Observations**:  
  - **Applied** in this case (reward 1).  
  - Attributes: `supplier_tier = "standard"`, `data_access = "personal"`.  
- **Rule Hypothesis**:  
  - **Required if** `supplier_tier = "standard"` **or** `data_access = "personal"`.  
- **Untested Possibilities**:  
  - May depend on `settlement_region` or `onsite_service`.  
- **Evidence**:  
  - Trajectory R13, Step 2: `check_id="A"` with reward 1.  

---

#### **Check B: Account Ownership**
- **Observations**:  
  - **Applied** in this case (reward 1).  
  - Attributes: `supplier_tier = "standard"`, `settlement_region = "overseas"`.  
- **Rule Hypothesis**:  
  - **Required if** `supplier_tier = "standard"` **or** `settlement_region = "overseas"`.  
- **Untested Possibilities**:  
  - May depend on `settlement_channel` or `data_access`.  
- **Evidence**:  
  - Trajectory R13, Step 3: `check_id="B"` with reward 1.  

---

#### **Check C: Direct Settlement Documents**
- **Observations**:  
  - **Not inspected** in this case.  
  - No reward or evidence.  
- **Rule Hypothesis**:  
  - **Not required** in this scenario (e.g., when `settlement_channel = "platform"`).  
  - **Untested**: May depend on `settlement_region` or `supplier_tier`.  
- **Evidence**:  
  - Trajectory R13: No inspection of `check_id="C"`.  

---

#### **Check D: Platform Payment Authorization**
- **Observations**:  
  - **Applied** in this case (reward 1).  
  - Attributes: `settlement_channel = "platform"`, `settlement_region = "overseas"`.  
- **Rule Hypothesis**:  
  - **Required if** `settlement_channel = "platform"` **or** `settlement_region = "overseas"`.  
- **Untested Possibilities**:  
  - May depend on `data_access` or `onsite_service`.  
- **Evidence**:  
  - Trajectory R13, Step 1: `check_id="D"` with reward 1.  

---

#### **Check E: Data Processing Terms**
- **Observations**:  
  - **Applied** in this case (reward 1).  
  - Attributes: `data_access = "personal"`, `supplier_tier = "standard"`.  
- **Rule Hypothesis**:  
  - **Required if** `data_access = "personal"` **or** `supplier_tier = "standard"`.  
- **Untested Possibilities**:  
  - May depend on `settlement_region` or `onsite_service`.  
- **Evidence**:  
  - Trajectory R13, Step 4: `check_id="E"` with reward 1.  

---

#### **Check F: Onsite Staff Credentials**
- **Observations**:  
  - **Not inspected** in this case.  
  - No reward or evidence.  
- **Rule Hypothesis**:  
  - **Not required** in this scenario (e.g., when `onsite_service = false`).  
  - **Untested**: May depend on `supplier_tier` or `settlement_region`.  
- **Evidence**:  
  - Trajectory R13: No inspection of `check_id="F"`.  

---

### **Key Constraints and Notes**
1. **Single Example Limitation**:  
   - This trajectory provides **no evidence** to establish "always" or "never" rules. Rules are **conditional on the observed attributes** in this case.  
   - For example, `check_id="D"` was applied here due to `settlement_channel = "platform"`, but other scenarios (e.g., `settlement_channel = "direct"`) may differ.  

2. **Unresolved Cases**:  
   - **Checks C and F** were not inspected, so their applicability remains **untested**.  
   - **All rules** are provisional and must be validated against additional trajectories.  

3. **Policy Alignment**:  
   - Each check depends on **at most two attributes**, as per the policy. The inferred rules align with this constraint.  

---

### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - For a new application, evaluate the five attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks apply using the provisional rules above.  
   - Example: If `settlement_channel = "platform"`, inspect `check_id="D"`.  

2. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `approve` if all applicable checks are consistent; otherwise, use `request_changes`.  

3. **Handle Defects**:  
   - Continue inspecting all applicable checks even if a defect is found.  

---

### **Citations**
- Trajectory R13, Steps 1–5: Observations for `check_id="A"`, `B`, `D`, and `E`.  
- No evidence for `check_id="C"` or `F`.  

This skill is **not a complete policy** but a **provisional guide** based on limited data. Further trajectories are required to validate or refine the rules.
