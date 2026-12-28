---
name: multi-select-pr05-r14
description: |
  Skill: Supplier Application Check Applicability Rules
---

### Skill: Supplier Application Check Applicability Rules  
**Based on the recorded trajectory (R14, T05), the following rules govern check applicability for the supplier application.**  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always applicable (rewarded 1).  
- **Evidence**: The applicant's name ("S1") matches the credential name ("S1").  
- **Unresolved**: No explicit attribute (e.g., `data_access`, `settlement_region`, etc.) is tied to this check in the trajectory.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always applicable (rewarded 1).  
- **Evidence**: The applicant's entity ID ("U1") matches the account owner's entity ID ("U1").  
- **Unresolved**: No attribute directly links this check to the application's profile.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Applicable when `settlement_channel` is **direct**.  
- **Evidence**: The certificate is valid, issuer verified, and valid on application date.  
- **Attribute**: `settlement_channel` ("direct") is the determining factor.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Applicable when `settlement_channel` is **platform**.  
- **Evidence**: Material is valid (authorized entity ID matches, signature verified).  
- **Reward**: 0 (not applicable, as `settlement_channel` is "direct").  
- **Unresolved**: No other attribute (e.g., `settlement_region`, `data_access`) is tied to this check.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Applicable when `data_access` is **personal**.  
- **Evidence**: Terms include "purpose limitation," "access control," and "deletion."  
- **Attribute**: `data_access` ("personal") is the determining factor.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Applicable when `onsite_service` is **true**.  
- **Evidence**: Employer entity ID matches, and qualification is valid.  
- **Attribute**: `onsite_service` (true) is the determining factor.  

---

### **Unresolved Cases**  
- **Checks A and B**: No explicit attribute is tied to their applicability in this trajectory. They may depend on other attributes (e.g., `supplier_tier` or `settlement_region`) not observed here.  
- **Check D**: Despite valid material, the reward is 0, indicating it is not applicable for `settlement_channel` = "direct."  

---

### **Procedure for Applying Rules**  
1. **Inspect checks** in any order.  
2. **Apply rules** based on the five attributes:  
   - `settlement_channel` (direct/platform) → C/D  
   - `data_access` (personal/anonymous/none) → E  
   - `onsite_service` (true/false) → F  
   - `supplier_tier` (standard/premium) → Not explicitly tied to any check in this trajectory.  
3. **Submit a report** with all applicable checks, their findings, and evidence IDs.  
4. **Decision**: "approve" if all checks are consistent; "request_changes" if any finding is defective.  

---

### **Final Report Example**  
For an application with:  
- `settlement_channel` = "direct"  
- `data_access` = "personal"  
- `onsite_service` = "true"  
- `supplier_tier` = "standard"  

**Applicable checks**: A, B, C, E, F  
**Findings**: All checks are consistent (e.g., "consistent" as in R14).  
**Decision**: `approve`  

**Note**: Unresolved cases (e.g., A and B) may require additional evidence or policy clarification.
