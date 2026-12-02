

### Reusable Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Always applicable.**  
   - **Reason:** The check compares the applicant's name with the credential, which is independent of other attributes.  
   - **Example:** In all trajectories (R01–R20), Check A was inspected and found consistent, regardless of other attributes.

2. **Check B (Account Ownership):**  
   - **Always applicable.**  
   - **Reason:** The check compares the account owner's entity ID with the applicant's, which is a fixed requirement.  
   - **Example:** In R05, Check B was applied and found consistent, even when there was a mismatch in other checks.

3. **Check C (Direct Settlement Documents):**  
   - **Applicable when `settlement_channel` is "direct".**  
   - **Reason:** The check verifies direct payment documents, which are only relevant for direct settlement channels.  
   - **Example:** In R01 and R05, Check C was applied (channel = direct). In R02 (channel = platform), Check C was not applied.

4. **Check D (Platform Payment Authorization):**  
   - **Applicable when `settlement_channel` is "platform".**  
   - **Reason:** The check verifies platform payment authorization, which is only relevant for platform channels.  
   - **Example:** In R02 and R09, Check D was applied (channel = platform). In R03 (channel = platform), Check D was applied and found consistent.

5. **Check E (Data Processing Terms):**  
   - **Applicable when `data_access` is "personal" or "anonymous".**  
   - **Reason:** The check ensures data processing terms are present, which is only required for non-"none" data access.  
   - **Example:** In R01 (data_access = personal), Check E was applied. In R02 (data_access = none), Check E was not applied.

6. **Check F (Onsite Staff Credentials):**  
   - **Applicable when `onsite_service` is true.**  
   - **Reason:** The check verifies onsite staff credentials, which is only relevant when onsite service is required.  
   - **Example:** In R01 and R02 (onsite_service = true), Check F was applied. In R03 (onsite_service = false), Check F was not applied.

---

**Procedure for Applying the Rules:**

1. **Determine Applicability:**  
   - For each check, apply the rule based on the public attributes of the current application.  
   - Example: If `settlement_channel` is "direct", Check C is applicable. If `data_access` is "personal", Check E is applicable.

2. **Inspect All Applicable Checks:**  
   - Inspect all checks that match the rules, even if a defect is found.  
   - Example: In R05, Check B was applied despite a mismatch in Check A.

3. **Submit Report with Findings:**  
   - Include only applicable checks in the report.  
   - Use the `submit_report` tool with findings and evidence IDs from the inspections.  
   - Decide `approve` if all checks are consistent, or `request_changes` if any finding is defective.

4. **Handle Edge Cases:**  
   - If a check is not applicable (e.g., `settlement_channel` is not "direct"), skip it.  
   - If a check is applied but not applicable (e.g., `data_access` is "none" for Check E), the reward is 0, but the check is still included in the report if inspected.

---

**Unresolved Cases:**  
- **Check E in R03:** The application had `data_access = anonymous`, which should make Check E applicable. However, in R03, Check E was not inspected. This may indicate an error in the trajectory or an oversight in the review process.  
- **Check C in R03:** The application had `settlement_channel = platform`, so Check C should not be applicable. However, Check C was inspected and found consistent. This may suggest a rule exception or a data inconsistency.

**Final Skill Output:**  
```markdown
### Supplier Review Check Applicability Rules

- **Check A (Entity Identity):** Always applicable.  
- **Check B (Account Ownership):** Always applicable.  
- **Check C (Direct Settlement Documents):** Applicable if `settlement_channel` is "direct".  
- **Check D (Platform Payment Authorization):** Applicable if `settlement_channel` is "platform".  
- **Check E (Data Processing Terms):** Applicable if `data_access` is "personal" or "anonymous".  
- **Check F (Onsite Staff Credentials):** Applicable if `onsite_service` is true.  

**Procedure:**  
1. Use the above rules to determine which checks are applicable for the current application.  
2. Inspect all applicable checks, even if defects are found.  
3. Submit a report with findings, evidence IDs, and a decision (`approve` or `request_changes`).  
4. Resolve unresolved cases (e.g., Check E in R03) by consulting additional data or rules.  
```