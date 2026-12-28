---
name: multi-select-pr10-r09
description: |
  Provisional Skill: Determining Applicability of Checks Based on Supplier Attributes
---

### Provisional Skill: Determining Applicability of Checks Based on Supplier Attributes

**Applicability Rules:**

1. **Check A (Entity Identity):**  
   - **Applies when:** Supplier tier is **premium** (observed in this case).  
   - **Evidence:** Reward of 1 in trajectory R09, with finding "consistent."  
   - **Unresolved:** No direct attribute (settlement_region, settlement_channel, data_access, onsite_service) is explicitly tied to Check A. However, the reward suggests it is always required, though this may not hold universally.  

2. **Check B (Account Ownership):**  
   - **Applies when:** Account owner entity ID does not match the applicant's (observed as a "mismatch" in trajectory R09).  
   - **Evidence:** Reward of 1, indicating applicability regardless of attributes.  
   - **Unresolved:** No attribute directly links to Check B’s condition.  

3. **Check C (Direct Settlement Documents):**  
   - **Applies when:** Settlement channel is **direct** (observed in this case).  
   - **Evidence:** Reward of 1, with consistent findings.  
   - **Rule:** If `settlement_channel = "direct"`, Check C is required.  

4. **Check D (Platform Payment Authorization):**  
   - **Does not apply when:** Settlement channel is **direct** (observed in this case).  
   - **Evidence:** Reward of 0, with consistent findings.  
   - **Rule:** If `settlement_channel = "platform"`, Check D is required.  

5. **Check E (Data Processing Terms):**  
   - **Applies when:** Data access is **personal** (observed in this case).  
   - **Evidence:** Reward of 1, with consistent findings.  
   - **Rule:** If `data_access = "personal"`, Check E is required.  

6. **Check F (Onsite Staff Credentials):**  
   - **Does not apply when:** Onsite service is **false** (observed in this case).  
   - **Evidence:** Reward of 0, with consistent findings.  
   - **Rule:** If `onsite_service = true`, Check F is required.  

---

### Key Distinguishments:  
- **Tested Possibility:** Check C applies when `settlement_channel = "direct"` (confirmed in this case).  
- **Ruled Out:** Check D does not apply here because `settlement_channel = "direct"` (not "platform").  
- **Unresolved:** Check A and B may be universally required, but no attribute directly links to their conditions.  

---

### Report Submission Procedure:  
For a new application, inspect all checks based on the above rules. For example:  
- If `settlement_channel = "direct"`, inspect Check C.  
- If `data_access = "personal"`, inspect Check E.  
- If `onsite_service = true`, inspect Check F.  
- Always inspect Check A and B unless evidence rules them out.  

**Example Report (for this case):**  
```json
{
  "checks": [
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V1"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V6"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"}
  ],
  "decision": "request_changes"
}
```  
**Decision:** `request_changes` if any check finds a defect (e.g., Check B).  

**Note:** This skill is based on the observed trajectory and does not generalize to all cases. Unresolved conditions (e.g., Check A) require further evidence.
