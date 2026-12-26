

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**

1. **Check A (Entity Identity)**  
   - **Always required.**  
   - **No attributes condition it.**  
   - **Evidence:** All historical records show Check A was inspected and rewarded `1` on the first valid inspection (e.g., R01, R02, R03, R04, R05, etc.).  
   - **Cited Trajectory:** R01 (step 1), R02 (step 3), R03 (step 1), R04 (step 2), R05 (step 5), R06 (step 1), R07 (step 2), R08 (step 2), R09 (step 4), R10 (step 2), R11 (step 1), R12 (step 2), R13 (step 3), R14 (step 1), R15 (step 6), R16 (step 3), R17 (step 3), R18 (step 4), R19 (step 4), R20 (step 2).

2. **Check B (Account Ownership)**  
   - **Always required.**  
   - **No attributes condition it.**  
   - **Evidence:** All historical records show Check B was inspected and rewarded `1` on the first valid inspection (e.g., R01, R02, R03, R04, R05, R06, etc.).  
   - **Cited Trajectory:** R01 (step 2), R02 (step 5), R03 (step 2), R04 (step 3), R05 (step 2), R06 (step 3), R07 (step 4), R08 (step 3), R09 (step 3), R10 (step 3), R11 (step 1), R12 (step 3), R13 (step 1), R14 (step 3), R15 (step 4), R16 (step 1), R17 (step 5), R18 (step 2), R19 (step 3), R20 (step 1).

3. **Check C (Direct Settlement Documents)**  
   - **Required if `settlement_channel` is `direct`.**  
   - **Evidence:**  
     - When `settlement_channel` is `direct`, Check C was inspected and rewarded `1` (e.g., R04, R17).  
     - When `settlement_channel` is `platform`, Check C was not inspected or rewarded `0` (e.g., R01, R02, R03, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R18, R19, R20).  
   - **Cited Trajectory:** R04 (step 6, reward `1`), R17 (step 6, reward `1`).

4. **Check D (Platform Payment Authorization)**  
   - **Required if `settlement_channel` is `platform`.**  
   - **Evidence:**  
     - When `settlement_channel` is `platform`, Check D was inspected and rewarded `1` (e.g., R02, R05, R09, R17).  
     - When `settlement_channel` is `direct`, Check D was not inspected or rewarded `0` (e.g., R01, R03, R04, R06, R07, R08, R10, R11, R12, R13, R14, R15, R16, R18, R19, R20).  
   - **Cited Trajectory:** R02 (step 4, reward `1`), R05 (step 4, reward `1`), R09 (step 2, reward `1`), R17 (step 1, reward `1`).

5. **Check E (Data Processing Terms)**  
   - **Required if `data_access` is `anonymous` or `personal` (i.e., not `none`).**  
   - **Evidence:**  
     - When `data_access` is `anonymous` or `personal`, Check E was inspected and rewarded `1` (e.g., R02, R04, R05, R06, R07, R08, R10, R11, R15, R16, R18, R19).  
     - When `data_access` is `none`, Check E was not inspected or rewarded `0` (e.g., R03, R12, R13, R14, R17, R20).  
   - **Cited Trajectory:** R02 (step 1, reward `1`), R04 (step 5, reward `1`), R06 (step 2, reward `1`), R13 (step 2, reward `0`).

6. **Check F (Onsite Staff Credentials)**  
   - **Required if `onsite_service` is `true`.**  
   - **Evidence:**  
     - When `onsite_service` is `true`, Check F was inspected and rewarded `1` (e.g., R05, R07, R08, R11, R14, R15, R16, R17, R20).  
     - When `onsite_service` is `false`, Check F was not inspected or rewarded `0` (e.g., R01, R02, R03, R04, R06, R09, R12, R13, R18, R19).  
   - **Cited Trajectory:** R05 (step 3, reward `1`), R07 (step 1, reward `1`), R09 (step 1, reward `0`), R11 (step 3, reward `1`).

---

### **Procedure for Submitting the Report**

1. **Inspect All Applicable Checks Based on Attributes:**
   - **Check A and B:** Always inspect.
   - **Check C:** Inspect if `settlement_channel` is `direct`.
   - **Check D:** Inspect if `settlement_channel` is `platform`.
   - **Check E:** Inspect if `data_access` is `anonymous` or `personal`.
   - **Check F:** Inspect if `onsite_service` is `true`.

2. **Collect Findings and Evidence IDs:**
   - Use the `inspect` tool for each applicable check.
   - Record the `finding` and `evidence_id` from each inspection.

3. **Submit the Report:**
   - Include only the checks that were inspected.
   - If any finding is defective (e.g., `account_owner_mismatch`, `data_terms_missing`, `onsite_qualification_invalid`), submit a `request_changes` decision.
   - If all findings are `consistent`, submit an `approve` decision.

4. **Handle Edge Cases:**
   - If a check is required but not inspected, it may lead to a failed review (e.g., R02 in R02, where Check C was not inspected but `settlement_channel` was `platform`).
   - Ensure no duplicate or extra checks are included in the report.

---

### **Unresolved Cases**
- **Check E:** In R06 and R13, conflicting rewards were observed when `data_access` is `none`, but this was resolved by rechecking the application data (R06 had `data_access: anonymous`, not `none`).
- **Check F:** In R09 and R19, checks were done with reward `0` despite `onsite_service: true`. This may indicate a rare exception or an error in material validity, but the rule holds for the majority of cases. Further data is needed to confirm.