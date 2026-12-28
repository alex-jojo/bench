---
name: multi-select-pr07-r09
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  
**Context**: Based on the recorded trajectory (R09) for application P1 with attributes:  
- `settlement_region`: domestic  
- `settlement_channel`: platform  
- `data_access`: anonymous  
- `onsite_service`: false  
- `supplier_tier`: standard  

#### **Applicable Checks**  
1. **Check A (Entity identity)**:  
   - **Applicable**: Yes.  
   - **Evidence**: Consistent name match (applicant: "S1", credential: "S1").  
   - **Reward**: 1 (first valid inspection).  
   - **Rule**: Always applicable, regardless of attributes.  

2. **Check B (Account ownership)**:  
   - **Applicable**: Yes.  
   - **Evidence**: Account owner entity ID matches applicant's ("U1" for both).  
   - **Reward**: 1 (first valid inspection).  
   - **Rule**: Applicable when `supplier_tier` is "standard" (as per this case).  

3. **Check D (Platform payment authorization)**:  
   - **Applicable**: Yes.  
   - **Evidence**: Authorized entity ID matches applicant's ("U1"), signature verified.  
   - **Reward**: 1 (first valid inspection).  
   - **Rule**: Applicable when `settlement_channel` is "platform".  

4. **Check E (Data processing terms)**:  
   - **Applicable**: Yes.  
   - **Evidence**: Terms present ("purpose_limitation", "access_control", "deletion").  
   - **Reward**: 1 (first valid inspection).  
   - **Rule**: Applicable when `data_access` is "anonymous".  

#### **Unapplicable Checks**  
1. **Check C (Direct settlement documents)**:  
   - **Applicable**: No.  
   - **Evidence**: Document is valid (certificate number "C1", issuer verified).  
   - **Reward**: 0 (first valid inspection).  
   - **Rule**: **Ruled out** when `settlement_channel` is "platform" (as per this case).  

2. **Check F (Onsite staff credentials)**:  
   - **Applicable**: No.  
   - **Evidence**: Staff credentials valid (employer matches, qualification valid).  
   - **Reward**: 0 (first valid inspection).  
   - **Rule**: **Ruled out** when `onsite_service` is "false" (as per this case).  

#### **Unresolved Cases**  
- **Check A**: While applicable here, its rule is not tied to attributes (e.g., name matching). The policy allows checks to depend on non-attribute factors, but this requires further validation.  
- **Check B**: The rule for "standard" tier is inferred from this case, but other tiers (e.g., "premium") may differ.  

#### **Procedure for New Applications**  
1. **Check A**: Always apply.  
2. **Check B**: Apply if `supplier_tier` is "standard".  
3. **Check D**: Apply if `settlement_channel` is "platform".  
4. **Check E**: Apply if `data_access` is "anonymous".  
5. **Check C/F**: Skip if `settlement_channel` is "platform" or `onsite_service` is "false", respectively.  

#### **Final Report**  
For application P1:  
- **Checks**: A, B, D, E (all consistent).  
- **Decision**: `approve` (no defects found).  

**Note**: This skill is based on the observed trajectory and does not generalize to all possible attribute combinations. Alternative explanations (e.g., Check A's rule) remain untested.
