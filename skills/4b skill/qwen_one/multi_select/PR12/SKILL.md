

### Reusable Skill: Supplier Application Review Checks

**Applicability Rules:**

1. **Check A (Entity Identity):**  
   - **Always applicable.**  
   - **Reason:** Inspected in all trajectories (R01–R20), regardless of attributes.  
   - **Trigger:** Always required.

2. **Check B (Account Ownership):**  
   - **Always applicable.**  
   - **Reason:** Inspected in all trajectories (R01–R20), regardless of attributes.  
   - **Trigger:** Always required.

3. **Check C (Direct Settlement Documents):**  
   - **Applicable if `settlement_channel` is "direct" or "platform".**  
   - **Reason:** Applied in R02, R03, R04, R08, R09, R10, R12, R13, R14, R18, R19, R20 (where `settlement_channel` is direct or platform).  
   - **Trigger:** `settlement_channel` is "direct" or "platform".

4. **Check D (Platform Payment Authorization):**  
   - **Applicable if `settlement_channel` is "platform" and `data_access` is not "none".**  
   - **Reason:** Applied in R01, R02, R03, R04, R05, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20 (where `settlement_channel` is platform and `data_access` is not "none").  
   - **Trigger:** `settlement_channel` is "platform" and `data_access` is "anonymous" or "personal".

5. **Check E (Data Processing Terms):**  
   - **Always applicable.**  
   - **Reason:** Inspected in all trajectories (R01–R20), regardless of attributes.  
   - **Trigger:** Always required.

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable if `onsite_service` is "true".**  
   - **Reason:** Applied in R01, R02, R03, R09, R11, R12, R13, R15, R17, R18, R19, R20 (where `onsite_service` is "true").  
   - **Trigger:** `onsite_service` is "true".

---

**Procedure for Submitting the Report:**

1. **Inspect all applicable checks** based on the above rules.  
2. **For each check**, use the `inspect` tool with the correct `check_id`.  
3. **Record findings and evidence IDs** from each inspection.  
4. **Submit the report** with all applicable checks, their findings, and evidence IDs.  
5. **Decision:**  
   - **Approve** if all checks pass (findings are "consistent").  
   - **Request Changes** if any check fails (e.g., "subject_identity_mismatch", "onsite_qualification_invalid", "account_owner_mismatch").  
6. **Ensure all applicable checks are included** even if defects are found.  

---

**Example: Trajectory R04 (settlement_region: overseas, settlement_channel: direct, data_access: personal, onsite_service: false, supplier_tier: premium)**  
- **Check C**: Applicable (settlement_channel is "direct").  
- **Check D**: Not applicable (settlement_channel is "direct", not "platform").  
- **Check F**: Not applicable (onsite_service is "false").  
- **Check A, B, E**: Always applicable.  

**Report:** Include checks A, B, C, E. If any fail, request changes.  

---

**Unresolved Cases:**  
- Check F: In R13, `onsite_service` is "true" but check F is not applied. This may be due to a policy exception or data inconsistency.  
- Check D: In R06 (settlement_channel: platform, data_access: none), check D is not applied. This may require further investigation.  

**Final Note:** This skill is derived from observed patterns in the trajectories and adheres to the policy that each check depends on at most two public attributes.