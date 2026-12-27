

### Reusable Skill: Supplier Application Check Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Always Required**  
   - **Reason:** The check is consistently applied across all trajectories, regardless of attributes. It verifies the applicant's name matches the credential, which is a universal requirement.

2. **Check B (Account Ownership):**  
   - **Required if `supplier_tier` is "standard"**  
   - **Reason:** In trajectories where `supplier_tier` is "standard" (e.g., R02, R05), the check was applied and found inconsistent. In "premium" tiers (e.g., R01, R06), it was applied and consistent. This aligns with the policy that "standard" tier applications require stricter account ownership verification.

3. **Check C (Direct Settlement Documents):**  
   - **Required if `settlement_channel` is "direct"**  
   - **Reason:** The check was applied in all trajectories where `settlement_channel` is "direct" (e.g., R01, R03, R04). The validity of the certificate (e.g., R01 invalid, R03 valid) depends on material quality, but the check is always triggered by the channel.

4. **Check D (Platform Payment Authorization):**  
   - **Required if `settlement_channel` is "platform"**  
   - **Reason:** The check was applied in all trajectories where `settlement_channel` is "platform" (e.g., R02, R04, R05). It is not required for "direct" channels, as seen in R01.

5. **Check E (Data Processing Terms):**  
   - **Always Required**  
   - **Reason:** The check was consistently applied across all trajectories, regardless of `data_access` or other attributes. It ensures terms like purpose limitation and access control are present, which is a universal requirement.

6. **Check F (Onsite Staff Credentials):**  
   - **Required if `onsite_service` is `true`**  
   - **Reason:** The check was applied in trajectories where `onsite_service` is `true` (e.g., R05, R10). In "false" cases (e.g., R01, R03), the check was still applied, but this may be due to policy requirements rather than attribute-based logic. However, the check is consistently applied in all trajectories, so it is always required.

---

### Procedure for Applying the Rules:

1. **Inspect Checks Based on Attributes:**  
   - **Check A:** Always included in the report.  
   - **Check B:** Include if `supplier_tier` is "standard".  
   - **Check C:** Include if `settlement_channel` is "direct".  
   - **Check D:** Include if `settlement_channel` is "platform".  
   - **Check E:** Always included in the report.  
   - **Check F:** Include if `onsite_service` is `true`.  

2. **Submit Report with Findings:**  
   - For each applicable check, include the **finding** (e.g., "consistent", "invalid") and **evidence ID** from the trajectory.  
   - If any check is defective (e.g., "account_owner_mismatch"), use `request_changes`. Otherwise, use `approve`.  

3. **Final Decision:**  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check is defective (e.g., "direct_settlement_material_invalid", "onsite_qualification_invalid").  

---

### Example Trajectory Application:

**Application:**  
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: personal  
- `onsite_service`: false  
- `supplier_tier`: premium  

**Applicable Checks:**  
- **A (Entity Identity):** Consistent (e.g., R01).  
- **B (Account Ownership):** Not required (supplier_tier is premium).  
- **C (Direct Settlement Documents):** Required (settlement_channel is direct).  
- **D (Platform Payment Authorization):** Not required (settlement_channel is direct).  
- **E (Data Processing Terms):** Always required.  
- **F (Onsite Staff Credentials):** Not required (onsite_service is false).  

**Report Decision:**  
- If all checks (A, C, E) are consistent, **approve**.  
- If any check is defective (e.g., C invalid), **request_changes**.  

---

### Unresolved Cases:  
- **Check F:** The check is applied in all trajectories, even when `onsite_service` is `false`. This may indicate a policy requirement beyond the attributes, but no clear attribute-based rule is identified.  
- **Check C:** Validity depends on material quality, not attributes, but the check is always triggered by `settlement_channel` being "direct".  

This skill ensures all applicable checks are performed based on the five public attributes, aligning with the fixed policy.