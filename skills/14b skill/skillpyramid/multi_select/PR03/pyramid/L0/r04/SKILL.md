---
name: multi-select-pr03-r04
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### **Applicability Rules**
Based on the trajectory **R04**, the following checks are inferred to apply under the observed conditions. Each rule depends on **at most two attributes** from the public application profile.

| **Check** | **Applicability Condition** | **Evidence** |
|----------|-----------------------------|--------------|
| **A (Entity identity)** | `supplier_tier == "premium"` | Reward `1` for this check in the trajectory. No other attributes tested. **Unresolved**: Does this apply to `standard` tier? |
| **B (Account ownership)** | `supplier_tier == "premium"` | Reward `1` for this check. **Unresolved**: Does this apply to `standard` tier? |
| **C (Direct settlement documents)** | `settlement_channel == "direct"` | Reward `1` in this case. **Confirmed**: This check applies when the settlement channel is direct. |
| **D (Platform payment authorization)** | `settlement_channel == "platform"` | Reward `0` in this case (channel is `direct`). **Confirmed**: This check is inapplicable for direct settlements. |
| **E (Data processing terms)** | `data_access == "personal"` | Reward `1` in this case. **Confirmed**: This check applies when personal data access is required. |
| **F (Onsite staff credentials)** | `onsite_service == true` | Reward `0` in this case (service is offsite). **Confirmed**: This check is inapplicable for offsite services. |

---

#### **Procedure for Applying Rules**
1. **Identify Application Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.
2. **Determine Applicable Checks**:
   - **Always Required**:
     - **C** if `settlement_channel == "direct"`.
     - **E** if `data_access == "personal"`.
     - **F** if `onsite_service == true`.
   - **Conditional on Tier**:
     - **A** and **B** if `supplier_tier == "premium"` (untested for `standard`).
   - **Excluded**:
     - **D** if `settlement_channel != "platform"`.
3. **Inspect and Report**:
   - Use `inspect` for each applicable check.
   - Submit a report with findings and evidence IDs for all applicable checks.
   - **Decision**: Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.

---

#### **Unresolved Cases**
- **A and B**: No evidence for `supplier_tier == "standard"`. Could these checks apply to standard-tier suppliers?
- **A and B**: No evidence for other combinations of attributes (e.g., `data_access` or `onsite_service`).

---

#### **Example Application (R04)**
- **Attributes**: `supplier_tier == "premium"`, `settlement_channel == "direct"`, `data_access == "personal"`, `onsite_service == false`.
- **Applicable Checks**: A, B, C, E.
- **Inapplicable Checks**: D (channel is direct), F (service is offsite).
- **Report**: Include checks A, B, C, E with findings and evidence IDs. Decision: `approve` if all findings are consistent.

---

#### **Notes**
- **No assumptions** about untested conditions (e.g., `supplier_tier == "standard"`).
- **Material validity** (e.g., defective documents) is separate from applicability and does not override the rules.
- **Budget**: Use up to 12 calls (including `submit_report`). Prioritize inspections for checks inferred to apply.
