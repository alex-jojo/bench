---
name: multi-select-pr12-r04
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Always required.**  
   - **Reason:** The check was successfully inspected (reward 1) regardless of attributes. The supplier's name and credential name matched (consistent finding), indicating it is always required.  
   - **Unresolved:** No attribute directly links to this check, but the policy requires checks to depend on at most two attributes. This may be an exception or require further evidence.

2. **Check B (Account Ownership):**  
   - **Always required.**  
   - **Reason:** The check was applied (reward 1) and found to have a mismatch (account owner mismatch). The supplier tier is "premium," but no attribute directly influences this check.  
   - **Unresolved:** The policy mandates dependency on two attributes, but no clear link exists in this case.

3. **Check C (Direct Settlement Documents):**  
   - **Applies when `settlement_channel` is "direct".**  
   - **Evidence:** The check was applied (reward 1) with `settlement_channel` set to "direct" and found consistent.  
   - **Untested Possibility:** If `settlement_channel` is "platform," this check may not apply.  

4. **Check D (Platform Payment Authorization):**  
   - **Applies when `settlement_channel` is "platform".**  
   - **Evidence:** The check was not applied (reward 0) because `settlement_channel` is "direct."  
   - **Untested Possibility:** If `settlement_channel` is "platform," this check may apply.  

5. **Check E (Data Processing Terms):**  
   - **Applies when `data_access` is "personal".**  
   - **Evidence:** The check was applied (reward 1) with `data_access` set to "personal" and found consistent.  
   - **Untested Possibility:** If `data_access` is "anonymous," this check may not apply.  

6. **Check F (Onsite Staff Credentials):**  
   - **Applies when `onsite_service` is "true".**  
   - **Evidence:** The check was not applied (reward 0) because `onsite_service` is "false."  
   - **Untested Possibility:** If `onsite_service` is "true," this check may apply.  

---

**Key Observations:**  
- **Check B** and **Check A** are always required, but their applicability is not tied to any attributes. This may violate the policy's requirement for checks to depend on two attributes.  
- **Check C** and **Check D** are mutually exclusive based on `settlement_channel`.  
- **Check E** is tied to `data_access`, while **Check F** depends on `onsite_service`.  

**Unresolved Cases:**  
- The applicability of **Check B** and **Check A** is not grounded in the five public attributes. Further evidence is needed to align these checks with the policy.  
- The policy may allow checks to be always required if no attributes influence them, but this requires clarification.  

**Procedure for Application:**  
1. For **Check A** and **Check B**, always include them in the report.  
2. For **Check C**, inspect if `settlement_channel` is "direct".  
3. For **Check D**, inspect if `settlement_channel` is "platform".  
4. For **Check E**, inspect if `data_access` is "personal".  
5. For **Check F**, inspect if `onsite_service` is "true".  

**Final Decision:**  
- Submit a report with all applicable checks, their findings, and evidence IDs. If any check is defective (e.g., mismatched account owner), use `request_changes`. Otherwise, approve.  

**Citation:**  
- Trajectory `R04`, steps 1–7, where checks B, C, E, and A were applied, and checks D and F were not.
