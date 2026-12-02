---
name: multi-select-pr02-r06
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules for Checks**
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observations**: In trajectory R06 (step 1), Check A was applied (reward 1) regardless of attributes. The finding was "consistent," indicating the applicant's name matched the credential.  
   - **Unresolved**: No attribute dependencies are explicitly tied to this check in the provided example. Further testing is needed to confirm if it is universally required.

2. **Check B (Account Ownership)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Observations**: In trajectory R06 (step 2), Check B was applied (reward 1) for a premium-tier supplier. The finding was "account_owner_mismatch," suggesting the check depends on the supplier tier.  
   - **Untested**: No evidence rules out dependency on other attributes (e.g., `settlement_region` or `data_access`).  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required if `onsite_service` is **true**.  
   - **Observations**: In trajectory R06 (step 3), Check F was applied (reward 1) because `onsite_service` was true. The finding was "consistent," confirming staff credentials matched.  
   - **Untested**: No evidence rules out dependency on `settlement_channel` or `data_access`.  

---

#### **Excluded Possibilities**
- **Check C (Direct Settlement Documents)**: Not applied in R06. The example does not provide evidence to infer its conditions.  
- **Check D (Platform Payment Authorization)**: Not applied in R06. No observations to rule out dependencies on `settlement_channel` or `settlement_region`.  
- **Check E (Data Processing Terms)**: Not applied in R06. No observations to infer its conditions.  

---

#### **Procedure for New Applications**
1. **Inspect Checks Based on Attributes**:  
   - Always inspect **Check A**.  
   - Inspect **Check B** if `supplier_tier` is **premium**.  
   - Inspect **Check F** if `onsite_service` is **true**.  
2. **Submit Report**:  
   - Include findings and evidence IDs from applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., "account_owner_mismatch" in Check B).  
   - Complete all applicable checks even after defects.  

---

#### **Citations**
- **Check A**: Trajectory R06, step 1 (reward 1).  
- **Check B**: Trajectory R06, step 2 (reward 1).  
- **Check F**: Trajectory R06, step 3 (reward 1).  

**Note**: This skill is based on limited data from one trajectory. Additional examples are needed to confirm general rules.
