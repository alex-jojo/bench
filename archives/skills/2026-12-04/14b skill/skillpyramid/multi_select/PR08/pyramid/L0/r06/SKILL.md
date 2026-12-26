---
name: multi-select-pr08-r06
description: |
  Provisional Skill for Supplier Review in PR01_multi_v1
---

### Provisional Skill for Supplier Review in PR01_multi_v1

#### **Applicability Rules (Observed Conditions)**
Based on the trajectory **R06**, the following checks are **required** under the observed conditions:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In trajectory R06, `settlement_channel` was "platform", and inspection of D returned a reward of **1**. The evidence confirmed the authorization entity matched the applicant.  
   - **Unresolved**: Whether this rule applies if `settlement_channel` is "direct" (not tested in this trajectory).

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **anonymous** or **personal**.  
   - **Observation**: In trajectory R06, `data_access` was "anonymous", and inspection of E returned a reward of **1**. The evidence confirmed all required terms were present.  
   - **Unresolved**: Whether this rule applies if `data_access` is "none" (not tested in this trajectory).

3. **Check A (Entity identity)**  
   - **Applies when**: Always required (no attribute dependency observed).  
   - **Observation**: Inspection of A returned a reward of **1**, with a "consistent" finding. The check compared the supplier name with the credential name.  
   - **Unresolved**: No attributes were explicitly tied to this check in the policy, but further data is needed to confirm if it is universally required.

4. **Check B (Account ownership)**  
   - **Applies when**: Always required (no attribute dependency observed).  
   - **Observation**: Inspection of B returned a reward of **1**, with a finding of "account_owner_mismatch". The check compared the applicant's entity ID with the account owner's.  
   - **Unresolved**: No attributes were explicitly tied to this check in the policy, but further data is needed to confirm if it is universally required.

---

#### **Untested Checks (No Observations in R06)**
- **Check C (Direct settlement documents)**:  
  - **Unresolved**: No inspection was performed in R06. Likely depends on `settlement_region` or `settlement_channel`, but this remains unconfirmed.  
- **Check F (Onsite staff credentials)**:  
  - **Unresolved**: No inspection was performed in R06. Likely depends on `onsite_service` (which was "false" here), but this remains unconfirmed.

---

#### **Procedure for Applying Rules**
1. **Inspect checks D and E** based on the observed attributes (`settlement_channel` and `data_access`).  
2. **Always inspect checks A and B** (no attribute dependency observed).  
3. **For untested checks (C, F)**:  
   - If `settlement_channel` is "direct", inspect C.  
   - If `onsite_service` is "true", inspect F.  
4. **Submit a report** with all applicable checks, their findings, and evidence IDs. Use `request_changes` if any finding is defective (e.g., B’s "account_owner_mismatch" in R06).

---

#### **Key Notes**
- A single trajectory (R06) does not confirm universal rules. For example, Check A and B may be required in all cases, but this requires validation across other trajectories.  
- **Do not assume** that untested attributes (e.g., `data_access` = "none") rule out checks. Only the evidence from R06 confirms applicability for D and E.  
- **Preserve alternative explanations** for checks C and F until further data is available.  

**Cite**: Trajectory R06, steps 1–5 (evidence IDs V1–V4).
