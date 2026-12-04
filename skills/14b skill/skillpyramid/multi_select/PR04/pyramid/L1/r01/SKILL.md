---
name: multi-select-pr04-r01
description: |
  Provisional Skill for Supplier Review Checks Using Applicability Determination
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on R01 Trajectory)**

| Check | Applicability Rule | Evidence from R01 | Unresolved Cases |
|-------|---------------------|-------------------|------------------|
| **A: Entity identity** | **Unresolved** | Applied with reward 1, but no attribute correlation. | No attributes link to this check. Requires more data. |
| **B: Account ownership** | **Unresolved** | Applied with reward 1, but no attribute correlation. | No attributes link to this check. Requires more data. |
| **C: Direct settlement documents** | **`settlement_channel == "direct"`** | Applied with reward 1 (matches `settlement_channel: direct`). | Confirmed by reward 1 and attribute match. |
| **D: Platform payment authorization** | **`settlement_channel == "platform"`** | Not applied (reward 0), as `settlement_channel: direct`. | Confirmed by reward 0 and attribute mismatch. |
| **E: Data processing terms** | **`data_access == "personal"` or `"anonymous"`** | Applied with reward 1 (matches `data_access: personal`). | Only tested for `personal`; `anonymous` untested. |
| **F: Onsite staff credentials** | **`onsite_service == true`** | Not applied (reward 0), as `onsite_service: false`. | Confirmed by reward 0 and attribute mismatch. |

---

#### **Procedure for Applying Rules**

[reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of applicable checks]

1. **Determine Applicable Checks:**  
   Use the `determine-check-applicability-based-on-attributes` skill to identify which checks are required based on the application's public attributes (settlement_channel, data_access, onsite_service, supplier_tier, settlement_region).

2. **Inspect Applicable Checks:**  
   For each check identified as applicable:
   - Call `inspect(application_id, check_id)` to retrieve findings and evidence.
   - Record the `finding` and `evidence_id` for each check.

3. **Submit Report:**  
   - Include all applicable checks in the report with their findings and evidence IDs.
   - Use `submit_report(application_id, report)` to finalize the review.
   - Decision logic:
     - **Approve** if all applicable checks are "consistent".
     - **Request changes** if any applicable check is "defective".

---

#### **Submission Decision Logic**
- **Approve** if all applicable checks are "consistent".  
- **Request changes** if any applicable check is "defective".  
- **Include only applicable checks** in the report (e.g., C, E in R01).

---

#### **Unresolved Cases**
- **Checks A and B:** No attributes correlate to their applicability.  
- **Check E:** Unconfirmed for `data_access == "anonymous"`.  
- **No evidence** for checks A/B being inapplicable (requires further testing).

---

#### **Citations**
- **R01 Trajectory:**  
  - Check C: `settlement_channel: direct` → reward 1.  
  - Check D: `settlement_channel: direct` → reward 0.  
  - Check E: `data_access: personal` → reward 1.  
  - Check F: `onsite_service: false` → reward 0.  
  - Checks A/B: Applied with reward 1, but no attribute link.
