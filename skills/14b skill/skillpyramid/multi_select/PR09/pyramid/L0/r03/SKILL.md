---
name: multi-select-pr09-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicable Rules from Observed Trajectory (R03)**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R03, the check was applied successfully (reward=1) for `settlement_channel: platform`. The finding was "consistent" with valid authorization.  
   - **Unresolved**: No other examples confirm this rule, but it aligns with the check's purpose (platform-specific authorization).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In trajectory R03, the check was applied successfully (reward=1) for `onsite_service: true`. The finding was "onsite_qualification_invalid", indicating the check is required for onsite service.  
   - **Unresolved**: No other examples confirm this rule, but the check's purpose (onsite staff verification) matches the condition.

3. **Check A (Entity identity)**  
   - **Observation**: Applied successfully (reward=1) in R03, but no clear attribute condition is evident.  
   - **Unresolved**: The check was performed regardless of `data_access: none`, which contradicts expectations (e.g., identity checks might be linked to data access tiers). Further data is needed to determine its dependency.

#### **Untested Possibilities**
- **Checks B, C, E**: No observations in R03 or other trajectories confirm their applicability.  
  - **Check B (Account ownership)**: Depends on `supplier_tier` or `data_access`? Unknown.  
  - **Check C (Direct settlement documents)**: Likely tied to `settlement_region == "overseas"` or `settlement_channel == "direct"`, but untested.  
  - **Check E (Data processing terms)**: May depend on `data_access == "personal"` or `data_access == "anonymous"`, but untested.

#### **Unruled-Out Conditions**
- **Check A**: Cannot conclude if it is always required or conditional on attributes (e.g., `data_access != "none"`).  
- **Check B, C, E**: No evidence to rule out their applicability under any conditions.

#### **Procedure for Applying Rules**
1. **Inspect checks D and F** based on observed attributes (`settlement_channel: platform` and `onsite_service: true`).  
2. **Inspect check A** if no other rules exclude it, though its dependency remains uncertain.  
3. **Skip checks B, C, E** unless additional attributes (e.g., `data_access`, `settlement_region`) suggest relevance.  
4. **Submit report** with findings from applicable checks. If any finding is defective (e.g., `onsite_qualification_invalid`), decide `request_changes`.

#### **Citations**
- **Check D**: Trajectory R03, step 2 (reward=1 for `settlement_channel: platform`).  
- **Check F**: Trajectory R03, step 1 (reward=1 for `onsite_service: true`).  
- **Check A**: Trajectory R03, step 3 (reward=1, but no clear attribute dependency).  

**Note**: This skill is provisional. Further data is required to confirm rules for checks A, B, C, and E.
