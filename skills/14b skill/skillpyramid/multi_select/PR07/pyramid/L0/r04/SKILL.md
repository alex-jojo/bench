---
name: multi-select-pr07-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R04)**

1. **Check A: Entity Identity**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R04, `supplier_tier` was "premium," and the check was applicable (reward = 1).  
   - **Unresolved**: No evidence for other tiers (e.g., "standard").  

2. **Check B: Account Ownership**  
   - **Applies when**: `settlement_channel` is **platform** *and* `data_access` is **none**.  
   - **Observation**: In R04, `settlement_channel` = "platform" and `data_access` = "none," and the check was applicable (reward = 1).  
   - **Unresolved**: No data to confirm if this rule holds for other combinations (e.g., `settlement_channel` = "direct").  

3. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R04, `settlement_channel` = "platform," and the check was applicable (reward = 1).  
   - **Unresolved**: No evidence for `settlement_channel` = "direct."  

4. **Checks C, E, F**  
   - **No evidence** for applicability in R04.  
   - **Unresolved**: Cannot infer conditions for these checks without additional data.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - For **Check A**, inspect if `supplier_tier` is "premium."  
   - For **Check B**, inspect if `settlement_channel` = "platform" *and* `data_access` = "none."  
   - For **Check D**, inspect if `settlement_channel` = "platform."  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., A, B, D in R04).  
   - Use findings and evidence IDs from successful inspections.  
   - **Decision**:  
     - `approve` if all applicable checks are "consistent."  
     - `request_changes` if any applicable check is "defective."  

---

#### **Limitations and Unresolved Cases**
- **Single-episode data**: Rules are provisional; more trajectories are needed to confirm.  
- **Check B**: Unclear if `data_access` = "none" is required or just a coincidental correlation.  
- **Checks C, E, F**: No evidence to infer applicability conditions.  

**Cite**: Trajectory R04 (steps 1–4).
