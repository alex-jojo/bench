---
name: multi-select-pr12-r18
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy  
**Based on Trajectory R18 (T05)**  

#### **Applicability Rules**  
Each check is a Boolean function of at most two public attributes. Evidence from this episode establishes:  

1. **Check A (Entity identity)**  
   - **Applicable** when the applicant's name matches the credential.  
   - **Observation**: Reward 1 (applied).  
   - **Unresolved**: The public attribute linking this condition is unclear (e.g., supplier_tier or settlement_region).  

2. **Check B (Account ownership)**  
   - **Applicable** when the applicant's entity ID matches the account owner's entity ID.  
   - **Observation**: Reward 1 (applied).  
   - **Unresolved**: Entity IDs are not public attributes, so this condition may depend on unobserved attributes or material data.  

3. **Check C (Direct settlement documents)**  
   - **Inapplicable** when settlement_region is overseas.  
   - **Observation**: Reward 0 (not applied).  
   - **Ruled Out**: Settlement_region = "overseas" prevents applicability, even though settlement_channel = "direct".  

4. **Check D (Platform payment authorization)**  
   - **Inapplicable** when settlement_region is overseas.  
   - **Observation**: Reward 0 (not applied).  
   - **Ruled Out**: Settlement_region = "overseas" prevents applicability, even though settlement_channel = "direct".  

5. **Check E (Data processing terms)**  
   - **Applicable** when data_access = "personal".  
   - **Observation**: Reward 1 (applied).  
   - **Confirmed**: Directly tied to the public attribute `data_access`.  

6. **Check F (Onsite staff credentials)**  
   - **Inapplicable** when onsite_service = "true".  
   - **Observation**: Reward 0 (not applied).  
   - **Ruled Out**: Onsite_service = "true" prevents applicability, even though staff credentials were valid.  

---

#### **Procedure for New Applications**  
1. **Check Applicability** based on the five public attributes:  
   - **Check A**: Always applicable (no explicit condition observed).  
   - **Check B**: Requires entity ID match (unresolved, may depend on material data).  
   - **Check C**: Applicable only if `settlement_region = "domestic"` and `settlement_channel = "direct"`.  
   - **Check D**: Applicable only if `settlement_region = "domestic"` and `settlement_channel = "platform"`.  
   - **Check E**: Applicable if `data_access = "personal"`.  
   - **Check F**: Applicable only if `onsite_service = "false"`.  

2. **Inspect Applicable Checks** in any order, using `inspect(application_id, check_id)`.  
3. **Submit Report** with findings and evidence IDs for all applicable checks.  
   - If any check has a defective finding (e.g., inconsistent), use `request_changes`.  
   - Otherwise, approve.  

---

#### **Unresolved Cases**  
- **Check A and B**: Conditions depend on non-public attributes (entity IDs) or unobserved rules.  
- **Check C and D**: Applicability may depend on `settlement_region` (e.g., domestic vs. overseas), but this is not explicitly confirmed.  

**Cite Trajectory**: R18 (steps 1–7).  
**Note**: A single example cannot establish universal rules. Further evidence is required to confirm conditions for Checks A, B, C, and D.
