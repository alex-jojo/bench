---
name: multi-select-pr09-r10
description: |
  Skill: Supplier Review Applicability Rules
---

### Skill: Supplier Review Applicability Rules  
**Based on the trajectory R10 (P1 application)**, the following rules govern check applicability:  

---

#### **Check A: Entity Identity**  
- **Applicability**: Always required.  
- **Evidence**: Inspected and found consistent (reward 1).  
- **Attributes**: Not directly tied to public attributes, but the policy mandates it as a universal check.  

---

#### **Check B: Account Ownership**  
- **Applicability**: Always required.  
- **Evidence**: Inspected and found defective (account owner mismatch, reward 1).  
- **Attributes**: Not tied to public attributes; policy requires it regardless.  

---

#### **Check C: Direct Settlement Documents**  
- **Applicability**: Required when `settlement_channel = "direct"`.  
- **Evidence**: Inspected and found consistent (reward 1).  
- **Attributes**: `settlement_channel` (direct) triggers this check.  

---

#### **Check D: Platform Payment Authorization**  
- **Applicability**: Unresolved.  
- **Evidence**: Not inspected in this trajectory.  
- **Attributes**: Likely required when `settlement_channel = "platform"`, but no evidence here.  

---

#### **Check E: Data Processing Terms**  
- **Applicability**: Required when `data_access = "personal"`.  
- **Evidence**: Inspected and found consistent (reward 1).  
- **Attributes**: `data_access` (personal) triggers this check.  

---

#### **Check F: Onsite Staff Credentials**  
- **Applicability**: Required when `onsite_service = true`.  
- **Evidence**: Inspected and found consistent (reward 1).  
- **Attributes**: `onsite_service` (true) triggers this check.  

---

### Untested Possibility vs. Ruled Out  
- **Untested**: Check D (Platform payment authorization) is not applicable in this case (`settlement_channel = "direct"`), but its applicability under `settlement_channel = "platform"` remains unresolved.  
- **Ruled Out**: No checks are definitively excluded based on this trajectory.  

---

### Report Submission Procedure  
1. **Inspect all applicable checks**:  
   - A, B, C, E, F (based on attributes).  
   - D is skipped unless `settlement_channel = "platform"`.  
2. **Submit findings**:  
   - Include `check_id`, `finding`, and `evidence_id` from inspections.  
   - Use `request_changes` if any check is defective (e.g., Check B).  
3. **Final Decision**:  
   - `approve` if all checks are consistent.  
   - `request_changes` if any check is defective (e.g., Check B).  

**Note**: This skill assumes the policy is fixed and checks depend on at most two attributes. Unresolved cases (e.g., Check D) require further evidence.
