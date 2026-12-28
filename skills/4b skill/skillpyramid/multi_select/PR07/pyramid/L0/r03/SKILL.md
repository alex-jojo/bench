---
name: multi-select-pr07-r03
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Applicable when** `supplier_tier` is **premium** and `data_access` is **personal**.  
   - **Evidence:** In the trajectory, the check was applied (reward 1) when the supplier tier was premium and data access was personal. The finding was consistent, indicating the check is valid under these conditions.

2. **Check B (Account Ownership):**  
   - **Applicable when** `supplier_tier` is **premium** and `settlement_region` is **domestic**.  
   - **Evidence:** The check was applied (reward 1) with the supplier tier as premium and domestic settlement region. The finding was consistent, confirming applicability under these conditions.

3. **Check C (Direct Settlement Documents):**  
   - **Applicable when** `settlement_channel` is **direct**.  
   - **Evidence:** The check was applied (reward 1) when the settlement channel was direct. The finding indicated material invalidity, but the check is still applicable due to the direct channel.

4. **Check D (Platform Payment Authorization):**  
   - **Not applicable when** `settlement_channel` is **direct**.  
   - **Evidence:** The check was inspected (reward 0) when the settlement channel was direct. The finding was consistent, but the reward was 0, indicating the check is not required under this condition.

5. **Check E (Data Processing Terms):**  
   - **Applicable when** `data_access` is **personal**.  
   - **Evidence:** The check was applied (reward 1) when data access was personal. The terms present (purpose limitation, access control, deletion) confirmed applicability.

6. **Check F (Onsite Staff Credentials):**  
   - **Not applicable when** `onsite_service` is **false**.  
   - **Evidence:** The check was inspected (reward 0) when onsite service was false. The finding was consistent, but the reward was 0, indicating the check is not required under this condition.

---

### Unresolved Cases and Alternative Explanations:

- **Check A:** The check is based on `supplier_tier` and `data_access`, but the public attributes do not explicitly include entity names. This may involve application-specific data not tied to the five public attributes, though the policy states checks depend on at most two public attributes. This could be an exception or an untested possibility.
  
- **Check D:** The check is not applicable when the settlement channel is direct, but the policy allows for checks to depend on at most two attributes. The reward of 0 for this check under direct settlement suggests it is not required, aligning with the settlement channel being a key factor.

- **Check F:** The check is not applicable when onsite service is false, but this is a direct mapping to the `onsite_service` attribute. No conflicting evidence is present in the trajectory to challenge this rule.

---

### Final Report Procedure:

For a new application, inspect all checks based on the above rules. Submit a report containing only applicable checks, their findings, and evidence IDs. Use `request_changes` if any finding is defective (e.g., check C's material invalidity). Complete all checks even if defects are found. Use the `submit_report` tool with the final decision based on observed findings.
