---
name: multi-select-pr03-r04
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  

#### **Applicability Rules Derived from Trajectory R04**  
1. **Check A (Entity Identity)**  
   - **Applicable** when the supplier's **data_access** is *personal* (observed in R04).  
   - **Untested Possibility**: May also depend on **supplier_tier** (e.g., premium tiers require stricter verification).  
   - **Evidence**: Reward of 1 for check A in R04, where `data_access` was *personal*.  

2. **Check B (Account Ownership)**  
   - **Applicable** when **data_access** is *personal* (observed in R04).  
   - **Ruled Out**: No evidence of applicability when `data_access` is *anonymous* or *none*.  
   - **Evidence**: Reward of 1 for check B in R04, where `data_access` was *personal*.  

3. **Check C (Direct Settlement Documents)**  
   - **Applicable** when **settlement_channel** is *direct* (observed in R04).  
   - **Ruled Out**: Not applicable for *platform* settlements.  
   - **Evidence**: Reward of 1 for check C in R04, where `settlement_channel` was *direct*.  

4. **Check D (Platform Payment Authorization)**  
   - **Inapplicable** when **settlement_channel** is *direct* (observed in R04).  
   - **Untested Possibility**: May apply to *platform* settlements or depend on **settlement_region**.  
   - **Evidence**: Reward of 0 for check D in R04, where `settlement_channel` was *direct*.  

5. **Check E (Data Processing Terms)**  
   - **Applicable** when **data_access** is *personal* (observed in R04).  
   - **Ruled Out**: Not applicable for *anonymous* or *none* data access.  
   - **Evidence**: Reward of 1 for check E in R04, where `data_access` was *personal*.  

6. **Check F (Onsite Staff Credentials)**  
   - **Inapplicable** when **onsite_service** is *false* (observed in R04).  
   - **Untested Possibility**: May apply to *premium* tiers or require **supplier_tier** validation.  
   - **Evidence**: Reward of 0 for check F in R04, where `onsite_service` was *false*.  

---

#### **Key Observations**  
- **Ruled Out**:  
  - Check D and F are explicitly inapplicable for *direct* settlements and *false* onsite service, respectively.  
  - Checks B, C, and E are tied to `data_access` being *personal*.  
- **Unresolved Cases**:  
  - Check A's applicability may depend on **supplier_tier** (e.g., premium tiers require identity checks).  
  - Check F's applicability could depend on **supplier_tier** or **settlement_region** (e.g., overseas operations).  
- **Limitations**:  
  - Single examples cannot confirm universal rules (e.g., Check A may require additional attributes).  
  - No evidence for interactions between **settlement_region** and other checks.  

#### **Procedure for Future Applications**  
1. **Inspect Checks Based on Attributes**:  
   - Apply checks C, E, and A if `data_access` is *personal*.  
   - Apply check B if `data_access` is *personal*.  
   - Skip checks D and F if `settlement_channel` is *direct* or `onsite_service` is *false*.  
2. **Submit Report**:  
   - Include all applicable checks with findings and evidence IDs from inspections.  
   - Use `approve` if no defective findings; otherwise, request changes.  
3. **Reserve One Call for Submission**:  
   - Ensure `submit_report` is called on the 12th call (or earlier if all checks are completed).  

#### **Citations**  
- **Trajectory R04**: Steps 1–7 provide evidence for applicability rules (e.g., check F's reward of 0 for `onsite_service: false`).  
- **Policy**: Each check depends on at most two attributes, independent of IDs or material quality.  

This skill is provisional and must be validated against additional trajectories to confirm edge cases.
