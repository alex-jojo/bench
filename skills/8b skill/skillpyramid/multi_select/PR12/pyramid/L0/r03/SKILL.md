---
name: multi-select-pr12-r03
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check C (Direct Settlement Documents)**  
   - **Applicable only if** `settlement_channel == "direct"`.  
   - **Evidence**: In the trajectory, `settlement_channel` was "platform" (reward 0), indicating inapplicability.  
   - **Untested Possibility**: Could depend on other attributes (e.g., `supplier_tier`), but no data supports this.  

2. **Check D (Platform Payment Authorization)**  
   - **Applicable if** `settlement_channel == "platform"`.  
   - **Evidence**: In the trajectory, `settlement_channel` was "platform" (reward 1).  
   - **Untested Possibility**: Could depend on `data_access`, but no data confirms this.  

3. **Check E (Data Processing Terms)**  
   - **Applicable if** `data_access` is "anonymous" or "personal".  
   - **Evidence**: In the trajectory, `data_access` was "anonymous" (reward 1).  
   - **Untested Possibility**: Could depend on `supplier_tier`, but no data confirms this.  

4. **Check A (Entity Identity)**  
   - **Unresolved**: Reward 1 in the trajectory, but the applicability depends on material facts (e.g., name match) not tied to public attributes.  
   - **Alternative Explanation**: May always apply, but this cannot be confirmed without further data.  

5. **Check B (Account Ownership)**  
   - **Unresolved**: Reward 1 in the trajectory, but the applicability depends on material facts (e.g., entity ID match) not tied to public attributes.  
   - **Alternative Explanation**: May always apply, but this cannot be confirmed without further data.  

6. **Check F (Onsite Staff Credentials)**  
   - **Unobserved**: No inspections or rewards in the trajectory.  
   - **Untested Possibility**: Could depend on `onsite_service` or `supplier_tier`, but no data supports this.  

#### **Key Observations**
- **Settlement Channel** directly determines applicability for checks C and D.  
- **Data Access** (anonymous/personal) may influence check E, but this is not definitively confirmed.  
- **Material Facts** (e.g., name match, entity ID) are used for checks A and B, but their relationship to public attributes remains unclear.  

#### **Unresolved Cases**
- **Checks A and B**: Applicability relies on material facts not linked to public attributes.  
- **Check F**: No evidence to infer rules.  
- **Check E**: Could depend on additional attributes (e.g., `supplier_tier`), but no data confirms this.  

#### **Procedure for New Applications**
1. **Inspect checks** based on public attributes:  
   - Check C if `settlement_channel == "direct"`.  
   - Check D if `settlement_channel == "platform"`.  
   - Check E if `data_access` is "anonymous" or "personal".  
2. **Include checks A and B** if material facts (e.g., name match, entity ID) align with the application.  
3. **Submit** findings with evidence IDs and decide `approve` if all applicable checks are consistent; otherwise, request changes.  

#### **Citations**
- **Trajectory R03**: Steps 1–6, rewards for checks A, B, D, E (1), and C (0).  
- **Public Attributes**: `settlement_channel`, `data_access`, and `supplier_tier` drive check applicability.  

This skill is provisional and requires further data to validate untested possibilities.
