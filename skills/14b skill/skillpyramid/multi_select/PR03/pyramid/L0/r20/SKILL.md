---
name: multi-select-pr03-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Rules from Observations (Trajectory R20)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R20, `onsite_service` was `true`, and the check was performed successfully with a reward of `1`.  
   - **Evidence:** The check validated the staff's employer and credential validity, aligning with the requirement for onsite services.  

---

#### **Unresolved Conditions (No Direct Evidence)**

- **Check A (Entity Identity):**  
  - **No attribute correlation identified.**  
  - **Observation:** Applied in R20 (reward `1`), but the public attributes (e.g., `supplier_tier`, `data_access`) do not directly explain its applicability.  
  - **Alternative:** May be universally required or tied to an unobserved attribute combination.  

- **Check B (Account Ownership):**  
  - **No attribute correlation identified.**  
  - **Observation:** Applied in R20 (reward `1`), but the mismatch between `applicant_entity_id` and `account_owner_entity_id` is unrelated to the public attributes.  
  - **Alternative:** May be universally required or depend on a private attribute (e.g., account owner ID).  

- **Check C (Direct Settlement Documents):**  
  - **Not inspected** in R20.  
  - **Unresolved:** No data to infer conditions.  

- **Check D (Platform Payment Authorization):**  
  - **Not inspected** in R20.  
  - **Unresolved:** No data to infer conditions.  

- **Check E (Data Processing Terms):**  
  - **Not inspected** in R20.  
  - **Unresolved:** No data to infer conditions.  

---

#### **Procedure for Applying Rules**

1. **Inspect Check F** if `onsite_service` is **true**.  
   - Use `inspect(application_id, "F")`.  
   - Include findings and evidence ID in the report if applicable.  

2. **Inspect Other Checks** (A, B, C, D, E) based on **available evidence** or **policy ambiguity**:  
   - If no rule is established, inspect all checks (as in R20).  
   - For checks with unresolved conditions, use `inspect` and include findings if rewarded.  

3. **Submit Report:**  
   - Include **only applicable checks** (those with reward `1` or defective findings).  
   - Use `submit_report` with:  
     - `decision`: `request_changes` if any finding is defective.  
     - `approve` otherwise.  

---

#### **Notes**
- **Single example limits:** R20 does not confirm universal or conditional rules for checks A, B, C, D, E.  
- **Preserve alternatives:** For checks without clear attribute dependencies, inspect and document findings as per policy.  
- **Budget constraint:** Use ≤12 calls, prioritizing checks with established rules (e.g., F) to avoid exhaustion.  

**Cited Trajectory:** R20 (steps 1–4).
