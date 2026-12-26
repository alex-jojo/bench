---
name: multi-select-pr06-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R16)**
1. **Check D (Platform Payment Authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R16, `settlement_channel` was "platform," and the check was applied with a reward of 1.  
   - **Evidence**: `observation.check_id == "D"` and `observation.reward == 1` in step 2.

2. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R16, `onsite_service` was true, and the check was applied with a reward of 1.  
   - **Evidence**: `observation.check_id == "F"` and `observation.reward == 1` in step 4.

#### **Unresolved Conditions**
- **Check A (Entity Identity)**: No clear attribute dependency. Applied in R16, but no attributes (e.g., `supplier_tier`, `settlement_region`) uniquely correlate with its applicability.  
- **Check B (Account Ownership)**: Applied in R16 (`supplier_tier == "premium"`), but no direct attribute link confirmed.  
- **Check C (Direct Settlement Documents)**: Not applied in R16 (`settlement_channel == "platform"`). Likely applies when `settlement_channel == "direct"`, but untested.  
- **Check E (Data Processing Terms)**: Not applied in R16 (`data_access == "none"`). May apply when `data_access == "personal"` or `"anonymous"`, but untested.

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - If `settlement_channel == "platform"`, inspect **Check D**.
   - If `onsite_service == true`, inspect **Check F**.
   - For other checks (A, B, C, E), no definitive attribute rules are established from this trajectory. Further data is required to determine their conditions.

2. **Submit report**:
   - Include findings and evidence IDs for all applicable checks (e.g., D and F in R16).
   - Use `decision: "approve"` if all applicable checks are consistent; otherwise, `request_changes`.

#### **Limitations**
- This skill is provisional and based on a single trajectory (R16).  
- Unresolved checks (A, B, C, E) require additional observations to confirm their attribute dependencies.  
- Avoid assuming always/never rules for untested conditions (e.g., `data_access == "none"` does not rule out Check E).  

#### **Citations**
- **Trajectory R16**:  
  - Check D: Step 2 (`settlement_channel == "platform"`, reward 1).  
  - Check F: Step 4 (`onsite_service == true`, reward 1).
