---
name: multi-select-pr03-r13
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory R13**
1. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R13, `settlement_channel` was **platform**, and the check was required (reward=1).  
   - **Evidence**: The mismatch in `applicant_entity_id` and `account_owner_entity_id` triggered a finding, but the rule is tied to the `settlement_channel` attribute.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In R13, `data_access` was **none**, and the check was inapplicable (reward=0).  
   - **Evidence**: No data processing terms are required if `data_access` is **none**.  

3. **Check A (Entity identity)**  
   - **Applies when**: **Unresolved**.  
   - **Observation**: Check was required (reward=1) in R13, but no attributes (e.g., `supplier_tier`, `data_access`) clearly correlate to its applicability.  
   - **Unresolved**: Requires more data to determine dependency on attributes.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R13, `onsite_service` was **false**, and the check was not required (uninspected).  
   - **Evidence**: No inspection occurred, but the rule aligns with `onsite_service` being **true**.  

5. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R13, `settlement_channel` was **platform**, and the check was not required (uninspected).  
   - **Unresolved**: No evidence of applicability in this trajectory.  

6. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R13, `settlement_channel` was **platform**, but the check was **uninspected**.  
   - **Unresolved**: May be required, but the example does not confirm.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  

2. **Select applicable checks** based on rules:  
   - **Check B**: If `settlement_channel` is **platform**, inspect.  
   - **Check E**: If `data_access` is **personal** or **anonymous**, inspect.  
   - **Check F**: If `onsite_service` is **true**, inspect.  
   - **Check C**: If `settlement_channel` is **direct**, inspect.  
   - **Check D**: If `settlement_channel` is **platform**, inspect.  
   - **Check A**: Always inspect (rule unresolved, but required in R13).  

3. **Submit report** with findings and evidence IDs.  
   - Use `request_changes` if any applicable check has a **defective** finding.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed; requires further data.  
- **Check D**: Rule inferred from `settlement_channel` but not tested in R13.  
- **Check C**: Rule inferred from `settlement_channel` but not tested in R13.  

---

#### **Example Application**
For an application with:  
```json
{
  "settlement_channel": "platform",
  "data_access": "none",
  "onsite_service": false
}
```  
**Required checks**: A, B (due to `platform`), E (inapplicable due to `none`), F (inapplicable due to `false`).  

**Report**: Include findings from checks A and B. If any finding is defective (e.g., B has `account_owner_mismatch`), decide `request_changes`.  

---

#### **Citations**
- **Trajectory R13**:  
  - Step 1: Check B (reward=1) for `settlement_channel=platform`.  
  - Step 2: Check E (reward=0) for `data_access=none`.  
  - Step 3: Check A (reward=1) with no clear attribute dependency.
