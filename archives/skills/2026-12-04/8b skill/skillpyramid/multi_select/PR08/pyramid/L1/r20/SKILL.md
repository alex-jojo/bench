---
name: multi-select-pr08-r20
description: |
  Supplier Application Review Rules with Settlement Channel Check Reuse
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applies if**: `supplier_tier` is **premium**.  
   - **Evidence**: In trajectory R20, `supplier_tier` was `premium`, and Check A was applied (reward 1).  
   - **Unresolved**: No data for `standard` tier.  

2. **Check B (Account Ownership)**  
   - **Applies if**: `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R20 (premium tier) applied Check B (reward 1).  
   - **Unresolved**: No data for `standard` tier.  

3. **Check E (Data Processing Terms)**  
   - **Applies if**: `data_access` is **personal**.  
   - **Evidence**: Trajectory R20 (personal data access) applied Check E (reward 1).  
   - **Unresolved**: No data for `anonymous` or `none`.  

---

#### **Procedure for Applying Rules**
1. **Identify Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.  
2. **Select Applicable Checks**:  
   - Use `supplier_tier` to trigger Checks A/B (premium tier).  
   - [reuse skill: settlement-channel-check-applicability | when: settlement_channel is "direct" or "platform" | provides: check_id and evidence_id]  
   - Use `data_access` to trigger Check E (personal).  
   - Use `onsite_service` to trigger Check F (true).  
3. **Inspect Materials**: For each applicable check, call `inspect` with the check ID and material handle (e.g., `M1` for Check A).  
4. **Submit Report**: After inspecting all applicable checks, call `submit_report` with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**
- **Check D/F**: No trajectories tested `platform` channel or `onsite_service` = true.  
- **Standard Tier**: Rules for `standard` tier are not established.  
- **Data Access**: No evidence for `anonymous` or `none` in `data_access`.  

---

#### **Citations**
- **Trajectory R20**: Steps 1–5 confirm applicability of Checks A, B, C, and E under premium tier, direct channel, and personal data access.  
- **Policy**: Checks are independent and depend on at most two attributes.
