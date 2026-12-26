---
name: multi-select-pr08-r07
description: |
  Supplier Review Applicability Rules with Reuse
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules Inferred from Trajectory R07**
1. **Check C/D Applicability**  
   [reuse skill: settlement-channel-check-applicability | when: settlement_channel is "direct" or "platform" | provides: check C or D applicability]  
   - **Evidence**: Trajectory R07 (Step 1) inspected Check D for `settlement_channel: "platform"`, earning a reward of 1.  
   - **Evidence**: Trajectory R07 (Step 2) inspected Check C for `settlement_channel: "direct"`, earning a reward of 1.  

2. **Check E (Data Processing Terms)**  
   - **Applicability Condition**: `data_access == "personal"`  
   - **Evidence**: Trajectory R07 (Step 3) inspected Check E for `data_access: "personal"`, earning a reward of 1.  

3. **Check B (Account Ownership)**  
   - **Applicability Condition**: `supplier_tier == "premium"`  
   - **Evidence**: Trajectory R07 (Step 4) inspected Check B for `supplier_tier: "premium"`, earning a reward of 1.  

4. **Check A (Entity Identity)**  
   - **Applicability Condition**: Always applicable (no attribute dependency observed).  
   - **Evidence**: Trajectory R07 (Step 2) inspected Check A unconditionally.  

5. **Checks C and F**  
   - **Applicability**: Untested in this trajectory.  

---

#### **Observations and Exclusions**
- **Rule Confirmation**:  
  - Check D is **required when** `settlement_channel` is "platform".  
  - Check C is **required when** `settlement_channel` is "direct".  
  - Check E is **required when** `data_access` is "personal".  
  - Check B is **required when** `supplier_tier` is "premium".  

- **Rule Exclusion**:  
  - Check A’s applicability is not tied to any tested attribute.  
  - No evidence rules out Check D’s applicability for non-platform settlements.  

---

#### **Procedure for Applying Rules**
1. **Select Applicable Checks**:  
   - Use `settlement-channel-check-applicability` to determine Check C or D based on `settlement_channel`.  
   - Inspect **Check E** if `data_access == "personal"`.  
   - Inspect **Check B** if `supplier_tier == "premium"`.  
   - Inspect **Check A** unconditionally.  

2. **Submit Report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any finding is defective.  
   - Complete all applicable checks before submission.  

3. **Unresolved Cases**:  
   - Check F requires additional data to determine conditions.  
   - Check A’s dependency remains undetermined.  

---

#### **Citations**
- **Trajectory R07**:  
  - Step 1: Check D applied for `settlement_channel: "platform"` (reward 1).  
  - Step 2: Check C applied for `settlement_channel: "direct"` (reward 1).  
  - Step 3: Check E applied for `data_access: "personal"` (reward 1).  
  - Step 4: Check B applied for `supplier_tier: "premium"` (reward 1).
