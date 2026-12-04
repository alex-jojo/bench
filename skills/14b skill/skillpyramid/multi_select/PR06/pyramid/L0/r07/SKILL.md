---
name: multi-select-pr06-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Observed Conditions and Applicability Rules**  
From trajectory **R07**, the following checks were applied and rewarded (1) on their first successful inspection, establishing provisional conditions:

1. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In this case, `settlement_channel` was `"platform"`, and the check passed with `finding: "consistent"`.  
   - **Unresolved**: Whether this rule holds for other `settlement_channel` values (e.g., `"direct"`) is untested.

2. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: `onsite_service` was `"true"` in this application, and the check passed.  
   - **Unresolved**: No data on whether this check is required when `onsite_service == false`.

3. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Unresolved**: No attributes were explicitly tied to this check’s applicability in this example. It may be required regardless of attributes, or depend on other factors not observed here.

---

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - Whether checks B, C, or E apply under any conditions (e.g., `data_access == "personal"` for E).  
  - Whether Check A is required for all applications or only when certain attributes (e.g., `supplier_tier == "premium"`) are present.  

- **Ruled Out**:  
  - No evidence suggests that Check D is required when `settlement_channel != "platform"` (e.g., `"direct"`).  
  - No evidence suggests that Check F is required when `onsite_service == false`.

---

**Procedure for Future Applications**  
1. **Inspect Check D** if `settlement_channel == "platform"`.  
2. **Inspect Check F** if `onsite_service == true`.  
3. **Inspect Check A** if no attribute conditions are known (tentative, as this example does not clarify its logic).  
4. **Submit a report** with only applicable checks and their findings. Use `approve` if all applicable checks pass; otherwise, `request_changes`.

**Note**: This skill is provisional and based on a single trajectory. Further data is needed to confirm or refine these rules.
