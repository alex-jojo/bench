---
name: multi-select-pr05-r04
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Applicable Checks and Conditions**
Based on the recorded trajectory (R04), the following rules are inferred for check applicability, grounded in the application's attributes and observed outcomes:

1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: Inspected and found consistent in the trajectory (step 1, reward 1).  
   - **Unresolved**: No attribute directly influences this check (e.g., supplier_tier, data_access).  

2. **Check B (Account ownership)**  
   - **Applicability**: Always required.  
   - **Evidence**: Inspected and found consistent in the trajectory (step 2, reward 1).  
   - **Unresolved**: No attribute directly influences this check.  

3. **Check C (Direct settlement documents)**  
   - **Applicability**: Required when **settlement_channel is "direct"**.  
   - **Evidence**: Inspected and found consistent in the trajectory (step 3, reward 1).  
   - **Untested**: Not applicable when **settlement_channel is "platform"**.  

4. **Check D (Platform payment authorization)**  
   - **Applicability**: Untested.  
   - **Possibility**: Required when **settlement_channel is "platform"** (inferred from Check C's rule).  

5. **Check E (Data processing terms)**  
   - **Applicability**: Untested.  
   - **Possibility**: Required when **data_access is "personal" or "anonymous"** (inferred from attribute definitions).  

6. **Check F (Onsite staff credentials)**  
   - **Applicability**: Untested.  
   - **Possibility**: Required when **onsite_service is "true"** (inferred from attribute definitions).  

---

#### **Key Observations**
- **Tested Rule**: Check C is required when **settlement_channel is "direct"** (confirmed by the trajectory).  
- **Untested Possibilities**:  
  - Check D (platform payment) may apply when **settlement_channel is "platform"**.  
  - Check E (data processing) may apply when **data_access is "personal" or "anonymous"**.  
  - Check F (onsite staff) may apply when **onsite_service is "true"**.  

- **Unresolved Cases**:  
  - Checks A and B are always required, but their applicability is not tied to attributes (policy allows this).  
  - Other checks (D, E, F) are not tested in this trajectory, so their rules remain unconfirmed.  

---

#### **Procedure for Applying Rules**
1. **For Check C**:  
   - If **settlement_channel is "direct"**, inspect and submit findings.  
   - If **settlement_channel is "platform"**, skip (unless policy requires otherwise).  

2. **For Other Checks**:  
   - **Check D**: Inspect if **settlement_channel is "platform"**.  
   - **Check E**: Inspect if **data_access is "personal" or "anonymous"**.  
   - **Check F**: Inspect if **onsite_service is "true"**.  

3. **Submit Report**: Include all applicable checks (A, B, C, and any others based on attributes). Use findings and evidence IDs from successful inspections.  

---

#### **Unconfirmed Rules**
- **Check D**: No evidence in this trajectory to confirm its applicability.  
- **Check E**: No evidence in this trajectory to confirm its applicability.  
- **Check F**: No evidence in this trajectory to confirm its applicability.  

**Note**: A single example (R04) cannot establish universal rules. Further trajectories are needed to validate or refute these hypotheses.
