---
name: multi-select-pr06-r07
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Observed Conditions)**
From trajectory **R07**, the following checks were **applicable** and rewarded with **1** on first inspection:

1. **Check D (Platform payment authorization)**  
   - **Condition**: `settlement_channel == "platform"`  
   - **Observation**: In the application, `settlement_channel` was "platform", and the check passed with evidence `V3`.  
   - **Conclusion**: This check is **required** when `settlement_channel` is "platform".

2. **Check F (Onsite staff credentials)**  
   - **Condition**: `onsite_service == true`  
   - **Observation**: The application had `onsite_service: true`, and the check passed with evidence `V2`.  
   - **Conclusion**: This check is **required** when `onsite_service` is "true".

3. **Check A (Entity identity)**  
   - **Condition**: Unclear (no direct attribute link observed).  
   - **Observation**: The check passed with `finding: "consistent"` and `evidence_id: "V1"`, but no explicit attribute dependency was identified.  
   - **Conclusion**: **Untested possibility**—may depend on other attributes (e.g., `supplier_tier` or `data_access`) or be universally required. Requires further data to confirm.

---

#### **Untested Checks (No Evidence in This Trajectory)**
- **Check B (Account ownership)**: Not inspected.  
  - **Possibility**: May depend on `supplier_tier` or `data_access` (e.g., required for "premium" tier or "personal" data access).  
  - **Unruled-out**: No evidence to confirm or reject applicability.

- **Check C (Direct settlement documents)**: Not inspected.  
  - **Possibility**: May depend on `settlement_region` (e.g., required for "domestic" settlements).  
  - **Unruled-out**: No evidence to confirm or reject applicability.

- **Check E (Data processing terms)**: Not inspected.  
  - **Possibility**: May depend on `data_access` (e.g., required for "personal" data access).  
  - **Unruled-out**: No evidence to confirm or reject applicability.

---

#### **Policy Constraints**
- **Each check depends on at most two attributes** (as per the policy).  
- **No attribute is universally required** for any check (e.g., `supplier_tier` or `settlement_region` may not trigger checks in all cases).  
- **Material validity does not affect applicability** (a defective check can still be applicable).

---

#### **Procedure for Future Applications**
1. **Inspect Check D** if `settlement_channel == "platform"`.  
2. **Inspect Check F** if `onsite_service == true`.  
3. **Inspect Check A** if `onsite_service == true` (tentative; confirm with additional data).  
4. **Leave other checks untested** unless attributes align with hypothesized conditions (e.g., `data_access: "personal"` for Check E).  
5. **Submit a report** with only applicable checks and their findings/evidence.  

**Unresolved Cases**:  
- Check A’s dependency is unconfirmed.  
- Checks B, C, E require further observations to identify conditions.  

**Cited Trajectory**: R07 (steps 1–4).
