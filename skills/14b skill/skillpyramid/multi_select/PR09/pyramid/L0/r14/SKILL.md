---
name: multi-select-pr09-r14
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

**Applicability Rules Based on Observations (Trajectory R14):**

1. **Check F (Onsite Staff Credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Evidence:** In R14, `onsite_service: true` triggered Check F (reward 1).  
   - **Finding:** Verified staff employer and credential validity.

2. **Check E (Data Processing Terms):**  
   - **Applies when:** `data_access` is **personal**.  
   - **Evidence:** In R14, `data_access: personal` triggered Check E (reward 1).  
   - **Finding:** Required purpose limitations, access controls, and deletion terms.

3. **Check C (Direct Settlement Documents):**  
   - **Applies when:** `settlement_channel` is **direct** **and** `settlement_region` is **domestic**.  
   - **Evidence:** In R14, `settlement_channel: direct` but `settlement_region: overseas` resulted in reward 0 (inapplicable).  
   - **Untested Possibility:** If `settlement_region` were domestic, Check C would apply.

4. **Check D (Platform Payment Authorization):**  
   - **Applies when:** `settlement_channel` is **platform**.  
   - **Evidence:** In R14, `settlement_channel: direct` resulted in reward 0 (inapplicable).  
   - **Untested Possibility:** If `settlement_channel` were platform, Check D would apply.

5. **Check A (Entity Identity):**  
   - **Applies always?**  
   - **Observation:** In R14, Check A was applied (reward 1), but no public attribute directly linked to its condition.  
   - **Unresolved:** No clear rule; may depend on unobserved attributes (e.g., credential name mismatch).

6. **Check B (Account Ownership):**  
   - **Applies when?**  
   - **Observation:** In R14, Check B was applied (reward 1), but no public attribute directly linked to its condition.  
   - **Unresolved:** No clear rule; may depend on unobserved attributes (e.g., entity ID comparison).

---

### Procedure for Future Applications:

1. **Inspect Checks Based on Attributes:**  
   - Use the above rules to select applicable checks.  
   - Example: If `onsite_service: true` and `data_access: personal`, inspect Checks F and E.  

2. **Handle Unresolved Checks (A, B):**  
   - **Check A:** Always inspect, as it was applied in R14.  
   - **Check B:** Inspect if account ownership data is present in the application (not tied to public attributes).  

3. **Submit Report:**  
   - Include only checks with confirmed applicability (via rewards or rules).  
   - Use findings and evidence IDs from inspections.  
   - If any finding is defective (e.g., Check A’s mismatch), set decision to `request_changes`.  

---

### Notes:  
- **Untested Possibilities:**  
  - Check C applies if `settlement_region: domestic`.  
  - Check D applies if `settlement_channel: platform`.  
- **Evidence IDs:** Use returned `evidence_id` from `inspect` for each check.  
- **Budget:** Limit inspections to 12 calls, including submission.  

**Citations:**  
- Trajectory R14, Steps 1–6 (rewards and findings for each check).  
- Public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`.
