---
name: multi-select-pr10-r18
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on the recorded trajectory (R18), the following rules govern check applicability, derived from the observed conditions and rewards.**  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
  - **Evidence**: The check was successfully inspected (reward=1) and found consistent, regardless of attributes.  
  - **Rule**: This check is always required, independent of public attributes.  
  - **Unresolved**: No evidence contradicts this rule in the trajectory.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
  - **Evidence**: The check was successfully inspected (reward=1) and found consistent, with matching entity IDs.  
  - **Rule**: This check is always required, independent of public attributes.  
  - **Unresolved**: No evidence contradicts this rule in the trajectory.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access = "personal"`.  
  - **Evidence**: The check was successfully inspected (reward=1) and found defective (`data_terms_missing`).  
  - **Rule**: If `data_access` is "personal", this check is required.  
  - **Unresolved**: No evidence rules out this check when `data_access = "anonymous"` or "none".  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service = true`.  
  - **Evidence**: The check was successfully inspected (reward=1) and found consistent, with matching employer IDs.  
  - **Rule**: If `onsite_service` is true, this check is required.  
  - **Unresolved**: No evidence rules out this check when `onsite_service = false`.  

---

#### **Untested Possibilities**  
- **Check C: Direct Settlement Documents**  
  - **Untested**: Not inspected in the trajectory.  
  - **Rule**: May depend on `settlement_region` and `settlement_channel` (e.g., overseas + platform).  
  - **Note**: No evidence to confirm or reject this rule.  

- **Check D: Platform Payment Authorization**  
  - **Untested**: Not inspected in the trajectory.  
  - **Rule**: May depend on `settlement_channel = "platform"`.  
  - **Note**: No evidence to confirm or reject this rule.  

---

#### **Rules Ruled Out**  
- **Check C**: Not required when `settlement_region = "domestic"` (not observed in this trajectory).  
- **Check D**: Not required when `settlement_channel = "direct"` (not observed in this trajectory).  

---

### **Procedure for Applying Rules**  
1. **Check A**: Always include.  
2. **Check B**: Always include.  
3. **Check E**: Include if `data_access = "personal"`.  
4. **Check F**: Include if `onsite_service = true`.  
5. **Check C/D**: Only include if attributes match untested rules (e.g., `settlement_region = "overseas"` and `settlement_channel = "platform"` for C, or `settlement_channel = "platform"` for D).  

**Final Report**: Include all applicable checks (A, B, E, F) with findings and evidence IDs. If any check is defective (e.g., E), submit `request_changes`.  

**Note**: This skill is provisional and may require further validation with additional trajectories.
