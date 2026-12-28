---
name: multi-select-pr01-r04
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**  
Based on the observed trajectory (R04, step 4), the following rules are inferred for the checks:

1. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Evidence**: The check was applied (reward = 1) regardless of attributes.  
   - **Unresolved**: The policy allows checks not tied to public attributes, but this contradicts the "at most two public attributes" rule. However, the example confirms it is always required.  

2. **Check C (Direct settlement documents)**  
   - **Applicability**: Required when `settlement_channel = "direct"`.  
   - **Evidence**: The application has `settlement_channel = "direct"`, and the check was applied (reward = 1).  
   - **Unresolved**: If `settlement_channel = "platform"`, this check may not apply.  

3. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required when `onsite_service = true`.  
   - **Evidence**: The application has `onsite_service = true`, and the check was applied (reward = 1).  
   - **Unresolved**: If `onsite_service = false`, this check may not apply.  

4. **Checks B, D, E**  
   - **Applicability**: Not tested in this trajectory.  
   - **Unresolved**:  
     - **Check B (Account ownership)**: May depend on `supplier_tier` and `data_access` (e.g., premium tier + personal data access).  
     - **Check D (Platform payment authorization)**: May depend on `settlement_region` and `settlement_channel` (e.g., overseas + platform).  
     - **Check E (Data processing terms)**: May depend on `data_access` and `supplier_tier` (e.g., personal data + premium tier).  

#### **Un-tested Possibilities**  
- **Check B**: Could be required for premium-tier suppliers with personal data access.  
- **Check D**: Could be required for overseas settlements via platform channels.  
- **Check E**: Could be required for suppliers with personal data access.  

#### **Rules Eliminated by Evidence**  
- **Check A**: Not tied to public attributes, but the example confirms it is always required.  
- **Check C**: Not required if `settlement_channel = "platform"`.  
- **Check F**: Not required if `onsite_service = false`.  

#### **Procedure for Applying Rules**  
1. **Check A**: Always include in the report.  
2. **Check C**: Include if `settlement_channel = "direct"`.  
3. **Check F**: Include if `onsite_service = true`.  
4. **Other checks (B, D, E)**: Inspect only if attributes align with inferred rules (e.g., check B for premium-tier suppliers).  

#### **Final Report Structure**  
- **Checks**: Include A, C, F (based on attributes).  
- **Decision**: `approve` if all checks are consistent; `request_changes` if any finding is defective.  
- **Evidence IDs**: Use `V2` (A), `V1` (C), `V3` (F) from the example.  

#### **Unresolved Cases**  
- The applicability of checks B, D, E depends on unobserved attributes (e.g., `supplier_tier`, `settlement_region`).  
- Check A’s requirement is not explained by public attributes, but the example confirms it is always applied.  

This skill is derived from the given trajectory and adheres to the policy of using at most two public attributes per check. Further evidence is needed to resolve ambiguities in checks B, D, and E.
