---
name: multi-select-pr06-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R08**
1. **Check C (Direct settlement documents)** applies when **settlement_channel is "direct"**.  
   - Observed in this case: `settlement_channel: direct` → reward 1 (applicable).  
   - Evidence: `observation.facts` included valid certificate details.  

2. **Check F (Onsite staff credentials)** applies when **onsite_service is true**.  
   - Observed in this case: `onsite_service: false` → reward 0 (inapplicable).  
   - Evidence: `observation.facts` showed `qualification_valid: false`, but the check was not required due to `onsite_service: false`.  

3. **Check B (Account ownership)**:  
   - **Untested possibility**: The check was applied (reward 1) in this case, but the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) do not directly link to account ownership.  
   - **Unresolved condition**: No clear dependency on public attributes. The check may be required by default or based on unobserved attributes (e.g., entity IDs not listed in the public attributes).  

#### **Untested vs. Ruled-Out Possibilities**
- **Untested**:  
  - Whether `supplier_tier: premium` affects any check (e.g., Check E for data processing terms).  
  - Whether `data_access: personal` triggers additional checks (e.g., Check E or F).  

- **Ruled Out**:  
  - **Check F** does not apply when `onsite_service: false` (reward 0 in this case).  
  - **Check C** does not apply when `settlement_channel: platform` (not observed here, but inferred from the rule).  

#### **Procedure for Future Applications**
1. **Inspect checks based on public attributes**:  
   - If `settlement_channel: direct`, inspect **Check C**.  
   - If `onsite_service: true`, inspect **Check F**.  
   - For **Check B**, inspect if entity ID matching is required (though no attribute dependency is confirmed).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., Check C here).  
   - Use findings and evidence IDs from successful inspections.  
   - Decide `approve` if all applicable checks are consistent; `request_changes` if any defect is found.  

#### **Caveats**
- This skill is provisional. A single example cannot establish always/never rules.  
- **Check B** requires further data to determine its dependency on public attributes.  
- **Checks A, D, E** remain untested in this trajectory and require additional observations.  

**Trajectory Reference**: R08, steps 1–3 (Check B: reward 1, Check C: reward 1, Check F: reward 0).
