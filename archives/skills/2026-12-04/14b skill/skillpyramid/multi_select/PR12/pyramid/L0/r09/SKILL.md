---
name: multi-select-pr12-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules (from Trajectory R09)**

1. **Check D (Platform Payment Authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Observation:** In trajectory R09, `settlement_channel` was "platform", and the first inspection of check D returned `reward: 1`. The evidence confirmed `authorized_entity_id == applicant_entity_id` and a valid signature.  
   - **Conclusion:** This check is **required** when the supplier uses a **platform** settlement channel.

2. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access != "none"`  
   - **Observation:** In trajectory R09, `data_access` was "anonymous", and the first inspection of check E returned `reward: 1`. The evidence confirmed all required terms (`purpose_limitation`, `access_control`, `deletion`) were present.  
   - **Conclusion:** This check is **required** when the supplier has **non-none** data access (i.e., "anonymous" or "personal").

---

#### **Unresolved Conditions (Insufficient Evidence)**

- **Check A (Entity Identity):**  
  - **Observed:** Applied in R09 (`reward: 1`), but no attribute directly linked to its applicability. The supplier name matched the credential, but this is not tied to any public attribute (e.g., `supplier_tier` was "premium" here).  
  - **Possibility:** May be required for **premium-tier** suppliers or always required.  
  - **Untested:** No other trajectories to confirm.

- **Check B (Account Ownership):**  
  - **Observed:** Applied in R09 (`reward: 1`), but no attribute directly linked. The `account_owner_entity_id` matched the applicant's.  
  - **Possibility:** May be required for **premium-tier** suppliers or when an account owner is explicitly defined.  
  - **Untested:** No other trajectories to confirm.

---

#### **Untested Checks (No Observations)**

- **Check C (Direct Settlement Documents):**  
  - **No evidence:** Not inspected in R09. Applicability unknown.  
  - **Possibility:** May depend on `settlement_region == "domestic"` or `settlement_channel == "direct"`.  

- **Check F (Onsite Staff Credentials):**  
  - **No evidence:** Not inspected in R09.  
  - **Possibility:** May depend on `onsite_service == true`.  

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes:**  
   - If `settlement_channel == "platform"`, inspect **D**.  
   - If `data_access != "none"`, inspect **E**.  
   - For **premium-tier** suppliers, inspect **A** and **B** (tentative).  
   - If `onsite_service == true`, inspect **F** (tentative).  
   - If `settlement_region == "domestic"` or `settlement_channel == "direct"`, inspect **C** (tentative).  

2. **Submit report:**  
   - Include only checks with `reward: 1` (applicable) and their findings/evidence IDs.  
   - Use `decision: approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Notes**  
- **No always/never rules** are inferred from a single trajectory.  
- **Unresolved conditions** (e.g., A, B, C, F) require further data to confirm.  
- **Evidence IDs** (e.g., `V1`, `V2`) are specific to the application and cannot be generalized.  

**Cited Trajectory:** R09 (steps 1–5).
