---
name: multi-select-pr04-r07
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
Based on the recorded trajectory (R07, step 5), the following checks are **always required** for the given application attributes, while others are **untested** or **ruled out**:

1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings.  
   - **Conditions**: Not explicitly tied to attributes (e.g., settlement_region, data_access).  
   - **Unresolved**: No evidence from this case to confirm if it is always required or conditional on other factors.

2. **Check B (Account Ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings.  
   - **Conditions**: Not explicitly tied to attributes (e.g., settlement_region, data_access).  
   - **Unresolved**: No evidence from this case to confirm if it is always required or conditional on other factors.

3. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required when **settlement_channel = "platform"**.  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings.  
   - **Conditions**: Matches the application's **settlement_channel = "platform"**.  
   - **Untested Possibility**: If **settlement_channel = "direct"**, this check might be inapplicable.

4. **Check E (Data Processing Terms)**  
   - **Applicability**: Required when **data_access = "anonymous"**.  
   - **Evidence**: The check was successfully inspected (reward = 1) with consistent findings.  
   - **Conditions**: Matches the application's **data_access = "anonymous"**.  
   - **Untested Possibility**: If **data_access = "none"** or **"personal"**, this check might be inapplicable.

5. **Check C (Direct Settlement Documents)**  
   - **Applicability**: **Not required** in this case.  
   - **Evidence**: The check was **not inspected** (untested).  
   - **Ruled Out**: The application's **settlement_channel = "platform"** (not "direct"), so this check is **inapplicable** here.  
   - **Unresolved**: If **settlement_channel = "direct"**, this check might be required.

6. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: **Not required** in this case.  
   - **Evidence**: The check was **not inspected** (untested).  
   - **Ruled Out**: The application's **onsite_service = false**, so this check is **inapplicable** here.  
   - **Unresolved**: If **onsite_service = true**, this check might be required.

---

### **Key Inferences**
- **Always Required**: Checks A, B, D, E are **always required** based on the recorded trajectory, but this cannot be generalized without further evidence.  
- **Conditional Requirements**: Checks D and E depend on specific attributes (**settlement_channel** and **data_access**, respectively).  
- **Untested Cases**: Checks C and F are **not applicable** in this case but may be required in other scenarios.  

---

### **Procedure for Submitting a Report**
1. **Inspect All Applicable Checks**:  
   - **A, B, D, E** (always required based on this case).  
   - **C, F** (untested, but may be required in other cases).  

2. **Submit Report**:  
   - Include **only applicable checks** with their findings and evidence IDs.  
   - Use **"approve"** if all checks are consistent; **"request_changes"** if any check is defective.  

3. **Example Report**:  
   ```json
   {
     "checks": [
       {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
       {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
       {"check_id": "D", "finding": "consistent", "evidence_id": "V3"},
       {"check_id": "E", "finding": "consistent", "evidence_id": "V2"}
     ],
     "decision": "approve"
   }
   ```  

---

### **Unresolved Cases**
- **Check C**: Requires further testing with **settlement_channel = "direct"**.  
- **Check F**: Requires further testing with **onsite_service = true**.  

This skill is provisional and should be updated with additional trajectories.
