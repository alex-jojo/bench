---
name: multi-select-pr12-r07
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R07**
1. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access = "personal"` **and** `supplier_tier = "premium"`.  
   - **Observation**: Applied in R07 (reward 1). The check required verifying "purpose limitation," "access control," and "deletion" terms, which were present.  
   - **Untested Possibility**: Could this check also apply if `data_access = "anonymous"`? No evidence in R07.  

2. **Check A (Entity identity)**  
   - **Applicable when**: `supplier_tier = "premium"` (implied by R07).  
   - **Observation**: Applied in R07 (reward 1). The applicant's name matched the credential.  
   - **Untested Possibility**: Could this check apply to `standard` tiers? No evidence in R07.  

3. **Check B (Account ownership)**  
   - **Applicable when**: `supplier_tier = "premium"` (implied by R07).  
   - **Observation**: Applied in R07 (reward 1). The applicant's entity ID matched the account owner's.  
   - **Untested Possibility**: Could this check apply if `settlement_region = "overseas"`? No evidence in R07.  

#### **Rules Not Established**
- **Checks C, D, F**: No observations in R07. Their applicability depends on other attributes (e.g., `settlement_region`, `settlement_channel`, `onsite_service`).  
- **Alternative Explanations**:  
  - Check E might also depend on `settlement_region = "overseas"` (since the application in R07 had this).  
  - Checks A/B could be required for all tiers, but R07 only tested premium.  

#### **Procedure for New Applications**
1. **Inspect Checks E, A, B** if `data_access = "personal"` **and** `supplier_tier = "premium"`.  
2. **Inspect Other Checks** (C, D, F) based on additional attributes (e.g., `settlement_region`, `onsite_service`).  
3. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if no defects; `request_changes` if any finding is defective.  

#### **Unresolved Cases**
- **Check C (Direct settlement documents)**: Requires `settlement_channel = "direct"`?  
- **Check D (Platform payment authorization)**: Requires `settlement_channel = "platform"`?  
- **Check F (Onsite staff credentials)**: Requires `onsite_service = true`?  

#### **Citations**
- **R07, Step 1**: Check E applied (`data_access = "personal"`, `supplier_tier = "premium"`).  
- **R07, Step 2**: Check A applied (`supplier_tier = "premium"`).  
- **R07, Step 3**: Check B applied (`supplier_tier = "premium"`).  

This skill is provisional and requires further data to confirm or refute alternative conditions.
