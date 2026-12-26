---
name: multi-select-pr02-r11
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### **Applicability Rules Derived from Trajectory R11**
Based on the inspection outcomes and rewards in trajectory **R11**, the following provisional rules govern check applicability:

1. **Check B (Account ownership)**  
   - **Applies when**: `settlement_region` is **overseas**.  
   - **Observation**: In R11, `settlement_region` was "overseas," and the first inspection of Check B earned a reward of **1**, confirming applicability.  
   - **Unresolved**: No evidence yet for whether this rule applies to `domestic` settlements.  

2. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R11, `settlement_channel` was "platform," and the first inspection of Check C earned a reward of **0**, confirming inapplicability.  
   - **Unresolved**: No evidence yet for whether this rule applies to "platform" or other channels.  

3. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R11, `settlement_channel` was "platform," and the first inspection of Check D earned a reward of **1**, confirming applicability.  
   - **Unresolved**: No evidence yet for whether this rule applies to "direct" settlements.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Apply the derived rules** to determine which checks are required:  
   - If `settlement_region` is **overseas**, inspect **Check B**.  
   - If `settlement_channel` is **direct**, inspect **Check C**.  
   - If `settlement_channel` is **platform**, inspect **Check D**.  
3. **Inspect all applicable checks** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs for all applicable checks. If any check returns a **defective finding**, submit `request_changes`; otherwise, approve.  

---

#### **Unresolved Conditions**
- **Check B**: No data on whether it applies when `settlement_region` is **domestic**.  
- **Check C**: No data on whether it applies when `settlement_channel` is **platform** or other values.  
- **Check D**: No data on whether it applies when `settlement_channel` is **direct**.  
- **Other checks (A, E, F)**: No evidence in this trajectory to infer their conditions.  

---

#### **Example Application**
For an application with:  
```json
{
  "settlement_region": "overseas",
  "settlement_channel": "platform"
}
```  
**Required checks**:  
- **Check B** (due to `settlement_region`),  
- **Check D** (due to `settlement_channel`).  

**Report**:  
```json
{
  "checks": [
    {"check_id": "B", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V3"}
  ],
  "decision": "approve"
}
```  

**Caveat**: This skill is provisional and must be validated against additional trajectories.
