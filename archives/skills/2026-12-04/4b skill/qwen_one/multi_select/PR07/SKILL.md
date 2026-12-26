

### Reusable Skill: Supplier Application Inspection Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Applicable Always**  
   - **Condition:** Compare the supplier's name with the credential name.  
   - **Public Attributes Involved:** None (always required).  
   - **Observations:** Always inspected and passed in all trajectories where applicable (e.g., R01, R05, R19).

2. **Check B (Account Ownership):**  
   - **Applicable When:** Account owner's entity ID matches the applicant's entity ID.  
   - **Public Attributes Involved:** `account_owner_entity_id` and `applicant_entity_id`.  
   - **Observations:** Applied in R01 (consistent), R05 (mismatch), R07 (consistent), and R19 (consistent).

3. **Check C (Direct Settlement Documents):**  
   - **Applicable When:** `settlement_channel` is "direct" and the certificate is valid.  
   - **Public Attributes Involved:** `settlement_channel`.  
   - **Observations:** Applied in R01 (valid), R03 (invalid), R04 (not applied due to channel), and R15 (valid).

4. **Check D (Platform Payment Authorization):**  
   - **Applicable Always**  
   - **Condition:** Verify platform payment authorization (signature verification).  
   - **Public Attributes Involved:** None (always required).  
   - **Observations:** Applied in R02 (consistent), R04 (consistent), R07 (consistent), and R14 (consistent).

5. **Check E (Data Processing Terms):**  
   - **Applicable Always**  
   - **Condition:** Ensure `data_access` is "personal" or "anonymous" and terms (purpose limitation, access control, deletion) are present.  
   - **Public Attributes Involved:** `data_access`.  
   - **Observations:** Applied in R01 (consistent), R05 (missing terms), R19 (consistent), and R18 (consistent).

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable When:** `onsite_service` is true and staff qualification is valid.  
   - **Public Attributes Involved:** `onsite_service`.  
   - **Observations:** Applied in R01 (not applicable due to `onsite_service` = false), R07 (valid), R08 (invalid), and R16 (valid).

---

**Procedure for Applying Rules:**

1. **Inspect All Checks:**  
   - **Check A:** Always inspect.  
   - **Check B:** Inspect if `account_owner_entity_id` matches `applicant_entity_id`.  
   - **Check C:** Inspect only if `settlement_channel` is "direct".  
   - **Check D:** Always inspect.  
   - **Check E:** Always inspect.  
   - **Check F:** Inspect only if `onsite_service` is true.

2. **Submit Report:**  
   - Include **all applicable checks** based on the above rules.  
   - If any check yields a **defective finding** (e.g., mismatch, invalid certificate), use `request_changes`.  
   - If all checks are **consistent**, use `approve`.

3. **Handle Edge Cases:**  
   - If a check is **not applicable** (e.g., `settlement_channel` is "platform" for Check C), skip it.  
   - If a check is **repeatedly inspected** (e.g., Check B in R05), ensure no duplicate entries.  

---

**Example Report for a New Application:**

```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V6"}
  ],
  "decision": "request_changes"
}
```

**Decision Logic:**  
- **Approve** if all checks are **consistent**.  
- **Request Changes** if any check is **defective** (e.g., mismatch, invalid certificate).  

This skill ensures all checks are applied based on the five public attributes, preserving unresolved cases (e.g., Check D's applicability) and adhering to the fixed policy.