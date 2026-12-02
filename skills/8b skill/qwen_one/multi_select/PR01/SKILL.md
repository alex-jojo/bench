

### Reusable Skill: Supplier Review Applicability Rules

**Rules for Check Applicability:**

1. **Check A (Entity Identity):**  
   - **Always required.**  
   - *Evidence:* All trajectories (R01–R20) applied Check A with reward 1, indicating it is always applicable regardless of other attributes.

2. **Check B (Account Ownership):**  
   - **Always required.**  
   - *Evidence:* All trajectories applied Check B with reward 1, indicating it is always applicable.

3. **Check C (Direct Settlement Documents):**  
   - **Required if** `settlement_channel == "direct"`.  
   - *Evidence:*  
     - R01 (direct): reward 1.  
     - R02 (platform): reward 0.  
     - R04 (direct): reward 1.  
     - R05 (direct): reward 1.  
     - R06 (direct): reward 1.  
     - R07 (direct): reward 1.  
     - R08 (direct): reward 1.  
     - R10 (direct): reward 1.  
     - R12 (direct): reward 1.  
     - R14 (direct): reward 1.  
     - R17 (direct): reward 1.  
     - R18 (direct): reward 1.  
     - R19 (platform): reward 0.  

4. **Check D (Platform Payment Authorization):**  
   - **Required if** `settlement_channel == "platform"`.  
   - *Evidence:*  
     - R01 (direct): reward 0.  
     - R02 (platform): reward 1.  
     - R09 (platform): reward 1.  
     - R10 (direct): reward 0.  
     - R16 (platform): reward 1.  
     - R19 (platform): reward 1.  

5. **Check E (Data Processing Terms):**  
   - **Required if** `data_access == "personal"`.  
   - *Evidence:*  
     - R01 (personal): reward 1.  
     - R02 (none): reward 0.  
     - R05 (personal): reward 1.  
     - R06 (personal): reward 1.  
     - R09 (personal): reward 1.  
     - R10 (anonymous): reward 0.  
     - R12 (personal): reward 1.  
     - R17 (personal): reward 1.  
     - R18 (personal): reward 1.  
     - R20 (anonymous): reward 0.  

6. **Check F (Onsite Staff Credentials):**  
   - **Required if** `onsite_service == true`.  
   - *Evidence:*  
     - R01 (true): reward 1.  
     - R02 (true): reward 1.  
     - R04 (true): reward 1.  
     - R05 (false): reward 0.  
     - R07 (true): reward 1.  
     - R08 (true): reward 1.  
     - R10 (true): reward 1.  
     - R12 (true): reward 1.  
     - R14 (true): reward 1.  
     - R15 (false): reward 0.  
     - R17 (true): reward 1.  
     - R18 (true): reward 1.  
     - R19 (false): reward 0.  

---

**Procedure for Applying the Rules:**

1. **Determine Applicable Checks:**  
   - Use the above rules to identify which checks apply based on the application's attributes.  
   - For example, if `settlement_channel == "direct"`, include Check C. If `data_access == "personal"`, include Check E.

2. **Inspect Applicable Checks:**  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Collect findings and evidence IDs from successful inspections.

3. **Submit Report:**  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `submit_report(application_id, report)` with a decision of `approve` if all findings are consistent, or `request_changes` if any defects are found.

**Unresolved Cases:**  
- **Check E:** While the rule `data_access == "personal"` aligns with most observations, R10 (data_access = "anonymous") and R13 (data_access = "anonymous") show no inspection, leaving minor ambiguity. However, the rule holds for all explicitly inspected cases.  
- **Check A and B:** No counterexamples found; always required.  

**Example Report for a New Application:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```