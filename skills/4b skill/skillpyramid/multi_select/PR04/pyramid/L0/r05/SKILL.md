---
name: multi-select-pr04-r05
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Check A (Entity Identity)**  
**Applicability**: Always required.  
**Condition**: The applicant's name matches the credential name.  
**Evidence**: The first successful inspection (step 1) confirmed consistency, with a reward of 1.  
**Untested Possibility**: Could the check be conditional on other attributes (e.g., supplier tier)?  
**Ruled Out**: No evidence suggests dependency on other attributes (settlement_region, data_access, etc.).  

---

#### **Check B (Account Ownership)**  
**Applicability**: Required when the applicant's entity ID does not match the account owner's.  
**Condition**: Entity ID mismatch (applicant_entity_id ≠ account_owner_entity_id).  
**Evidence**: The first successful inspection (step 3) found a mismatch, with a reward of 1.  
**Untested Possibility**: Could the check depend on settlement_region or supplier tier?  
**Ruled Out**: No evidence links this check to settlement_region or supplier_tier.  

---

#### **Check C (Direct Settlement Documents)**  
**Applicability**: Not required.  
**Condition**: Not applicable when the settlement_channel is **platform** (as in this case).  
**Evidence**: First successful inspection (step 6) had a reward of 0, indicating inapplicability.  
**Untested Possibility**: Could the check apply if data_access is "personal"?  
**Ruled Out**: The application has data_access = "anonymous", and the check was not triggered.  

---

#### **Check D (Platform Payment Authorization)**  
**Applicability**: Required when the settlement_channel is **platform**.  
**Condition**: Settlement_channel = "platform" (as in this case).  
**Evidence**: First successful inspection (step 4) confirmed consistency, with a reward of 1.  
**Untested Possibility**: Could the check depend on supplier_tier?  
**Ruled Out**: No evidence links this check to supplier_tier.  

---

#### **Check E (Data Processing Terms)**  
**Applicability**: Required when data_access is **anonymous** and all terms (purpose limitation, access control, deletion) are present.  
**Condition**: data_access = "anonymous" and terms_present = ["purpose_limitation", "access_control", "deletion"].  
**Evidence**: First successful inspection (step 5) confirmed consistency, with a reward of 1.  
**Untested Possibility**: Could the check apply if data_access is "personal"?  
**Ruled Out**: The application has data_access = "anonymous", and the check was triggered.  

---

#### **Check F (Onsite Staff Credentials)**  
**Applicability**: Not required.  
**Condition**: Not applicable when onsite_service is **false** (as in this case).  
**Evidence**: First successful inspection (step 2) had a reward of 0, indicating inapplicability.  
**Untested Possibility**: Could the check apply if data_access is "personal"?  
**Ruled Out**: The application has data_access = "anonymous", and the check was not triggered.  

---

### **Final Report Procedure**  
1. **Inspect all checks**: A, B, D, E (applicable based on conditions).  
2. **Submit report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `request_changes` if any finding is defective (e.g., Check B found a mismatch).  
   - Exclude non-applicable checks (C, F).  
3. **Decision**:  
   - `request_changes` if any check fails (e.g., Check B).  
   - `approve` if all checks are consistent.  

### **Unresolved Cases**  
- **Check C**: No evidence confirms applicability in cases where settlement_channel is "platform".  
- **Check F**: No evidence confirms applicability when onsite_service is "false".  

This skill is grounded in the trajectory's observations and adheres to the policy of using at most two attributes per check.
