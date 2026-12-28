---
name: multi-select-pr02-r15
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: The check was inspected and found consistent (finding: "consistent") in the trajectory.  
- **Public Attributes**: Not explicitly tied to any attributes (e.g., supplier_tier, data_access). However, the policy mandates checks depend on at most two attributes. This check may be universally required, though its exact condition remains unresolved due to insufficient evidence.  

#### **Check B: Account Ownership**  
- **Applicability**: Required when **supplier_tier is "premium"**.  
- **Evidence**: Inspected and found applicable (reward: 1) in the trajectory. The supplier_tier was "premium", and the finding was an "account_owner_mismatch".  
- **Public Attributes**: **supplier_tier**.  

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when **settlement_channel is "direct"**.  
- **Evidence**: Inspected and found consistent (finding: "consistent") in the trajectory. The settlement_channel was "direct".  
- **Public Attributes**: **settlement_channel**.  

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Unresolved.  
- **Evidence**: Not inspected in the trajectory. No evidence to determine its condition.  

#### **Check E: Data Processing Terms**  
- **Applicability**: Unresolved.  
- **Evidence**: Not inspected in the trajectory. No evidence to determine its condition.  

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when **onsite_service is "true"**.  
- **Evidence**: Inspected and found consistent (finding: "consistent") in the trajectory. The onsite_service was "true".  
- **Public Attributes**: **onsite_service**.  

---

### Unresolved Cases  
- **Check A**: No public attribute explicitly links to its applicability. The trajectory shows it was applied, but its condition remains ambiguous.  
- **Check D and E**: No evidence from the trajectory to determine their applicability.  

### Key Policy Inference  
- **Check B**: Applicable when **supplier_tier is "premium"** (trajectory: supplier_tier = "premium", check applied).  
- **Check C**: Applicable when **settlement_channel is "direct"** (trajectory: settlement_channel = "direct", check applied).  
- **Check F**: Applicable when **onsite_service is "true"** (trajectory: onsite_service = "true", check applied).  

### Final Decision for the Report  
- **Checks to Include**: A, B, C, F (all applicable based on public attributes).  
- **Finding for B**: "account_owner_mismatch" (defective, requires changes).  
- **Decision**: "request_changes" (due to B's defect).  

This skill is grounded in the trajectory's observed conditions and the policy's constraints. Unresolved checks (D, E, and A) require further evidence.
