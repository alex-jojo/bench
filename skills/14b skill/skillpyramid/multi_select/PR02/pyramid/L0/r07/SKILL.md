---
name: multi-select-pr02-r07
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R07)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Condition**: Likely applies when `data_access` is **personal** (as this application had `data_access: personal`).  
   - **Unconfirmed**: No other examples to confirm this rule. Could apply under other conditions (e.g., `supplier_tier: premium`).

2. **Check B (Account ownership)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Condition**: Likely applies when `settlement_region` is **domestic** (as this application had `settlement_region: domestic`).  
   - **Unconfirmed**: No other examples to confirm this rule. Could apply under other conditions (e.g., `supplier_tier: premium`).

3. **Check E (Data processing terms)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Condition**: Likely applies when `data_access` is **personal** (as this application had `data_access: personal`).  
   - **Unconfirmed**: No other examples to confirm this rule. Could apply under other conditions (e.g., `supplier_tier: premium`).

4. **Check F (Onsite staff credentials)**  
   - **Observation**: Did not apply (reward 0).  
   - **Condition**: Likely **inapplicable** when `onsite_service` is **false** (as this application had `onsite_service: false`).  
   - **Unconfirmed**: No evidence that it applies when `onsite_service` is **true**.

5. **Check C (Direct settlement documents)**  
   - **Observation**: Did not apply (reward 0).  
   - **Condition**: Likely **inapplicable** when `settlement_channel` is **direct** (as this application had `settlement_channel: direct`).  
   - **Unconfirmed**: No evidence that it applies when `settlement_channel` is **platform**.

6. **Check D (Platform payment authorization)**  
   - **Observation**: Did not apply (reward 0).  
   - **Condition**: Likely **inapplicable** when `settlement_channel` is **direct** (as this application had `settlement_channel: direct`).  
   - **Unconfirmed**: No evidence that it applies when `settlement_channel` is **platform**.

---

#### **Procedure for Applying Rules**

1. **Review Public Attributes**:  
   - For the current application, identify the values of `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.

2. **Determine Applicable Checks**:  
   - **Check A**: Apply if `data_access` is **personal**.  
   - **Check B**: Apply if `settlement_region` is **domestic**.  
   - **Check E**: Apply if `data_access` is **personal**.  
   - **Check F**: Skip if `onsite_service` is **false**.  
   - **Check C**: Skip if `settlement_channel` is **direct**.  
   - **Check D**: Skip if `settlement_channel` is **direct**.

3. **Submit Report**:  
   - Include only checks determined to apply (based on the above rules).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective** finding (e.g., `data_terms_missing` for Check E), submit `request_changes`. Otherwise, submit `approve`.

---

#### **Unresolved Cases**

- **Check A, B, E**: The observed conditions (e.g., `data_access: personal`, `settlement_region: domestic`) may not be the only triggers. No evidence rules out other combinations (e.g., `supplier_tier: premium` alone).  
- **Check F, C, D**: The observed conditions (e.g., `onsite_service: false`, `settlement_channel: direct`) may not be the only inapplicable triggers. No evidence confirms applicability under alternative conditions.  

**Cite**: Trajectory R07, steps 1–6 (rewards and findings). No further evidence provided.
