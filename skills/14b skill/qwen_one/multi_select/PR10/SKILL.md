

### Reusable Skill for Supplier Application Review

#### Applicability Rules for Each Check

1. **Check A (Entity Identity)**  
   - **Always required**.  
   - **Rule**: Always inspect, regardless of application attributes.  
   - **Observation**: Every trajectory inspected Check A, and its first successful inspection always rewarded 1.  

2. **Check B (Account Ownership)**  
   - **Always required**.  
   - **Rule**: Always inspect, regardless of application attributes.  
   - **Observation**: Every trajectory inspected Check B, and its first successful inspection always rewarded 1.  

3. **Check C (Direct Settlement Documents)**  
   - **Required if `settlement_channel` is `direct`**.  
   - **Rule**: Inspect if the supplier uses direct settlement.  
   - **Observation**: Trajectories with `settlement_channel: direct` (e.g., R02, R06, R07) inspected Check C. Trajectories with `settlement_channel: platform` (e.g., R01) did not.  

4. **Check D (Platform Payment Authorization)**  
   - **Required if `settlement_channel` is `platform`**.  
   - **Rule**: Inspect if the supplier uses platform-based payments.  
   - **Observation**: Trajectories with `settlement_channel: platform` (e.g., R02, R15, R16) inspected Check D. Trajectories with `settlement_channel: direct` (e.g., R01) did not.  

5. **Check E (Data Processing Terms)**  
   - **Required if `data_access` is `personal` or `anonymous`**.  
   - **Rule**: Inspect if the supplier has access to personal or anonymous data.  
   - **Observation**: Trajectories with `data_access: personal` or `anonymous` (e.g., R02, R03, R05) inspected Check E. Trajectories with `data_access: none` (e.g., R06, R08) did not.  

6. **Check F (Onsite Staff Credentials)**  
   - **Required if `onsite_service` is `true`**.  
   - **Rule**: Inspect if the supplier provides onsite services.  
   - **Observation**: Trajectories with `onsite_service: true` (e.g., R03, R05, R07) inspected Check F. Trajectories with `onsite_service: false` (e.g., R01, R02) did not.  

---

### Procedure for Submitting the Report

1. **Identify Required Checks**  
   - Use the rules above to determine which checks apply to the current application.  

2. **Inspect Each Applicable Check**  
   - Call `inspect(application_id, check_id)` for each applicable check.  
   - Record the `finding` and `evidence_id` from the first successful inspection.  

3. **Submit the Report**  
   - Use `submit_report(application_id, report)` with:  
     - `checks`: An array of objects with `check_id`, `finding`, and `evidence_id`.  
     - `decision`: `approve` if all applicable checks are valid; `request_changes` if any finding is defective.  

---

### Example Workflow for a New Application

**Application Attributes**:  
- `settlement_region: overseas`  
- `settlement_channel: direct`  
- `data_access: personal`  
- `onsite_service: true`  
- `supplier_tier: premium`  

**Applicable Checks**:  
- **Check A**: Required (always).  
- **Check B**: Required (always).  
- **Check C**: Required (`settlement_channel: direct`).  
- **Check D**: Not required (`settlement_channel: direct`).  
- **Check E**: Required (`data_access: personal`).  
- **Check F**: Required (`onsite_service: true`).  

**Steps**:  
1. Inspect A, B, C, E, F.  
2. Collect findings and evidence IDs.  
3. If all findings are valid, submit `approve`. Otherwise, submit `request_changes`.  

---

### Notes on Unresolved Cases  
- **Check C**: In some cases (e.g., R01), `settlement_channel: direct` but Check C was not inspected. This may indicate an exception or incomplete data.  
- **Check D**: In R19, `settlement_channel: platform` but Check D was not inspected. Further data may clarify the rule.  
- **Check E**: In R08, `data_access: none` but Check E was inspected. This may suggest an edge case or a rule based on other attributes.  

Always verify with the most recent observations and apply the rules conservatively.