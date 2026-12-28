---
name: multi-select-pr02-r11
description: |
  Skill Output
---

### Skill Output

**Provisional Skill: Supplier Application Review Rules**  
Based on the trajectory and public attributes, the following rules govern check applicability:

---

#### **Check A: Entity Identity**  
- **Unresolved**: No observations or evidence in the trajectory.  
- **Possible Conditions**: May depend on the supplier's name or credential name (not public attributes).  

---

#### **Check B: Account Ownership**  
- **Applicable**: When the account owner's entity ID matches the applicant's entity ID.  
- **Public Attributes**: Not directly tied to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
- **Unresolved**: The check's applicability is based on entity IDs, which are not part of the public attributes.  

---

#### **Check C: Direct Settlement Documents**  
- **Not Applicable**: When the settlement_channel is **platform** (not direct).  
- **Rule**: Applicable only if **settlement_channel is direct**.  
- **Evidence**: Trajectory step 2 shows a reward of 0 for this check when the channel is platform.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicable**: When the settlement_channel is **platform**.  
- **Rule**: Applicable if **settlement_channel is platform**.  
- **Evidence**: Trajectory step 3 shows a reward of 1 for this check when the channel is platform.  

---

#### **Check E: Data Processing Terms**  
- **Unresolved**: No observations in the trajectory.  
- **Possible Conditions**: May depend on **data_access** (e.g., "none" may imply no terms are required).  

---

#### **Check F: Onsite Staff Credentials**  
- **Unresolved**: No observations in the trajectory.  
- **Possible Conditions**: May depend on **onsite_service** (e.g., if **onsite_service is true**, the check is required).  

---

### Key Distinctions  
- **Tested Possibility**: Check **C** is ruled out when **settlement_channel is platform** (trajectory step 2).  
- **Untested Possibility**: Check **B** depends on entity IDs (not public attributes), leaving its applicability ambiguous.  
- **Alternative Explanations**:  
  - Check **D** is tied to **settlement_channel** (platform).  
  - Check **C** is tied to **settlement_channel** (direct).  

### Policy Notes  
- The organization's policy is fixed, but the checks are based on at most two public attributes.  
- Trajectory **R11** confirms that Check **D** applies when **settlement_channel is platform**, and Check **C** does not apply when **settlement_channel is platform**.  
- Check **B** remains unresolved due to reliance on entity IDs, which are not part of the public attributes.  

### Report Procedure  
For a new application:  
1. Inspect **Check B** (Account Ownership) if entity IDs match.  
2. Inspect **Check C** (Direct Settlement Documents) if **settlement_channel is direct**.  
3. Inspect **Check D** (Platform Payment Authorization) if **settlement_channel is platform**.  
4. Submit a report with findings and decision based on applicable checks.  

**Note**: Unresolved checks (A, E, F) require further evidence or policy clarification.
