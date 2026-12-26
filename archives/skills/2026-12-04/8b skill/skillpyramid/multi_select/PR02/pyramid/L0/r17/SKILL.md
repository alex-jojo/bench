---
name: multi-select-pr02-r17
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R17, check D was applied for an application with `settlement_channel: "platform"`. The reward of 1 confirms its applicability under this condition.  
   - **Unresolved**: No counterexamples in this dataset; requires validation with other trajectories.

2. **Check A (Entity Identity)**  
   - **Applicable when**: **Always required** (no attribute dependency observed).  
   - **Evidence**: In R17, check A was applied regardless of attributes. The reward of 1 suggests it is always required, but this cannot be generalized without further data.  
   - **Unresolved**: Single example cannot confirm an "always" rule; may depend on unobserved attributes.

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: In R17, check F was applied for an application with `onsite_service: true`. The reward of 1 confirms this dependency.  
   - **Unresolved**: No counterexamples in this dataset.

4. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Evidence**: In R17, check B was applied for a `supplier_tier: "premium"` application. The reward of 1 supports this condition.  
   - **Unresolved**: Requires validation with non-premium-tier applications.

5. **Check C (Direct Settlement Documents)**  
   - **Applicable when**: `settlement_channel == "direct"` (untested).  
   - **Unresolved**: Not applied in R17; no evidence to confirm or rule out. May depend on `settlement_region` or other attributes.

6. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access == "personal"` (untested).  
   - **Unresolved**: Not applied in R17; no evidence to confirm or rule out. May depend on `data_access` or other attributes.

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - Use `settlement_channel`, `onsite_service`, and `supplier_tier` to determine applicability for checks D, F, and B, respectively.  
   - Always inspect Check A (entity identity) regardless of attributes.  
   - Inspect Checks C and E only if their conditions (e.g., `settlement_channel == "direct"` or `data_access == "personal"`) are met, but these remain untested.

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs from this episode.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes` if any defective material is found.  
   - Ensure no duplicate or extra checks are included.

---

#### **Unresolved Cases**
- **Check C and E**: No evidence from R17 to determine their conditions.  
- **Check A**: Single example cannot confirm an "always" rule; may depend on unobserved attributes.  
- **Check D, F, B**: Rules are supported by R17 but require validation with other trajectories.

#### **Citations**
- **Check D**: Trajectory R17, Step 1 (`settlement_channel: "platform"`).  
- **Check A**: Trajectory R17, Step 2 (always applied).  
- **Check F**: Trajectory R17, Step 3 (`onsite_service: true`).  
- **Check B**: Trajectory R17, Step 4 (`supplier_tier: "premium"`).  

This skill is provisional and must be validated with additional trajectories to confirm generalizability.
