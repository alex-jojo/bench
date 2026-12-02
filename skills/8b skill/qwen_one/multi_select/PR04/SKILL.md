

### Reusable Skill for Supplier Application Review

#### **Applicability Rules for Each Check**

1. **Check A (Entity Identity)**  
   - **Rule**: Always applicable.  
   - **Reasoning**: Across all trajectories, Check A was inspected and rewarded (reward = 1) regardless of attributes. This suggests it is a mandatory check, independent of any attribute combinations.

2. **Check B (Account Ownership)**  
   - **Rule**: Applicable if `settlement_channel == "direct"`.  
   - **Reasoning**: In R01, R02, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, Check B was applied when `settlement_channel == "direct"`. When `settlement_channel == "platform"`, it was skipped (e.g., R03, R13).

3. **Check C (Direct Settlement Documents)**  
   - **Rule**: Applicable if `onsite_service == false`.  
   - **Reasoning**: In R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, Check C was applied when `onsite_service == false`. When `onsite_service == true`, it was skipped (e.g., R03).

4. **Check D (Platform Payment Authorization)**  
   - **Rule**: Applicable if `settlement_channel == "platform"`.  
   - **Reasoning**: In R01, Check D was inspected but not rewarded (reward = 0), indicating it was not applicable. However, in R07, R14, R17, and others, Check D was applied when `settlement_channel == "platform"` (e.g., R07: `settlement_channel == "platform"`).

5. **Check E (Data Processing Terms)**  
   - **Rule**: Applicable if `data_access != "none"`.  
   - **Reasoning**: In R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20, Check E was applied when `data_access` was "personal" or "anonymous". When `data_access == "none"`, it was skipped (e.g., R06).

6. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Applicable if `onsite_service == true` and `data_access == "personal"`.  
   - **Reasoning**: In R011, Check F was applied when `onsite_service == true` and `data_access == "personal"`. In R03, `onsite_service == true` but `data_access == "personal"`, and Check F was skipped, suggesting a possible exception. However, R011 confirms the rule holds in some cases.

---

#### **Procedure for Applying Rules and Submitting the Report**

1. **Determine Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.  
2. **Select Applicable Checks**:  
   - **Check A**: Always include.  
   - **Check B**: Include if `settlement_channel == "direct"`.  
   - **Check C**: Include if `onsite_service == false`.  
   - **Check D**: Include if `settlement_channel == "platform"`.  
   - **Check E**: Include if `data_access != "none"`.  
   - **Check F**: Include if `onsite_service == true` and `data_access == "personal"`.  
3. **Inspect Checks**: Perform inspections in any order, ensuring each applicable check is inspected exactly once.  
4. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs from inspections.  
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.  

---

#### **Unresolved Cases**

- **Check F**: Conflicting observations (e.g., R03: `onsite_service == true`, `data_access == "personal"`, but Check F was skipped). Further data is needed to confirm if `data_access == "personal"` is a strict requirement or if other factors (e.g., tier) influence applicability.  
- **Check D**: In R01, `settlement_channel == "direct"` but Check D was not applicable (reward = 0), suggesting possible exceptions or additional conditions.  

---

#### **Example Application**

For an application with:  
- `settlement_channel == "direct"`  
- `onsite_service == false`  
- `data_access == "personal"`  

**Applicable Checks**: A, B, C, E.  
**Report**: Include findings from inspections of these checks. If all are consistent, submit with `approve`.  

---

This skill ensures compliance with the fixed policy by systematically applying attribute-based rules derived from historical data.