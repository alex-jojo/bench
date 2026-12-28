---
name: multi-select-pr01-r16
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

#### **Check A (Entity Identity)**  
**Applicability**: Always required.  
**Conditions**: The check applies regardless of public attributes, as evidenced by the first successful inspection (reward 1) in trajectory R16. The finding "consistent" indicates the applicant's name matches the credential, though no public attribute directly determines this.  
**Untested Possibility**: The check might depend on attributes like `supplier_tier` or `data_access`, but the evidence does not confirm this.  
**Ruled Out**: No evidence rules out applicability based on public attributes.  

#### **Check B (Account Ownership)**  
**Applicability**: Always required.  
**Conditions**: The check applies when the account owner's entity ID does not match the applicant's (as in trajectory R16, where `applicant_entity_id` ≠ `account_owner_entity_id`). The reward 1 confirms applicability.  
**Untested Possibility**: The check might depend on `settlement_region` or `data_access`, but the evidence does not clarify this.  
**Ruled Out**: No evidence rules out applicability based on public attributes.  

#### **Check C (Direct Settlement Documents)**  
**Applicability**: Never required.  
**Conditions**: The check is not triggered by the public attributes. The application's `settlement_channel` is "platform", which excludes direct payments. No inspection evidence is provided, so its applicability remains unresolved.  
**Untested Possibility**: The check might depend on `settlement_region` or `supplier_tier`, but no evidence supports this.  
**Ruled Out**: The check is not required when `settlement_channel` is "platform", as in this case.  

#### **Check D (Platform Payment Authorization)**  
**Applicability**: Always required.  
**Conditions**: The check applies when `settlement_channel` is "platform" (as in trajectory R16). The first successful inspection (reward 1) confirms this.  
**Untested Possibility**: The check might depend on `settlement_region` or `data_access`, but the evidence does not clarify this.  
**Ruled Out**: No evidence rules out applicability based on public attributes.  

#### **Check E (Data Processing Terms)**  
**Applicability**: Never required.  
**Conditions**: The check is not triggered by the public attributes. The application's `data_access` is "none", which may imply no need for data processing terms. No inspection evidence is provided, so its applicability remains unresolved.  
**Untested Possibility**: The check might depend on `data_access` or `supplier_tier`, but no evidence supports this.  
**Ruled Out**: The check is not required when `data_access` is "none", as in this case.  

#### **Check F (Onsite Staff Credentials)**  
**Applicability**: Never required.  
**Conditions**: The check does not apply when `onsite_service` is false (as in trajectory R16). The first inspection (reward 0) indicates it is not applicable.  
**Untested Possibility**: The check might depend on `onsite_service` or `supplier_tier`, but the evidence confirms it is not required.  
**Ruled Out**: The check is explicitly ruled out by `onsite_service` being false.  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always apply, as the entity identity check is independent of public attributes.  
2. **Check B**: Always apply, as account ownership is a critical verification.  
3. **Check D**: Always apply when `settlement_channel` is "platform".  
4. **Check F**: Skip when `onsite_service` is false.  
5. **Check C and E**: Skip based on `settlement_channel` and `data_access` respectively, as no evidence confirms their applicability.  

### **Report Submission**  
- **Include**: Checks A, B, D (found consistent or mismatched).  
- **Exclude**: Checks C, E, F (based on public attributes).  
- **Decision**: `request_changes` if any finding is defective (e.g., Check B's mismatch).  

### **Unresolved Cases**  
- **Check C**: No evidence confirms applicability based on public attributes.  
- **Check E**: No evidence confirms applicability based on public attributes.  

This skill is grounded in trajectory R16's observations and the fixed review policy. Further evidence is needed to resolve ambiguous checks.
