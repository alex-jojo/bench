---
name: multi-select-pr10-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R12)**

| **Check** | **Applicability Condition** | **Observations** | **Unresolved Cases** |
|----------|-----------------------------|------------------|----------------------|
| **A (Entity identity)** | Always required? | Applied in R12 (reward=1). No attribute-specific pattern identified. | No data to confirm dependency on attributes. |
| **B (Account ownership)** | `settlement_channel == "platform"` | Applied in R12 (reward=1). Matches `settlement_channel: platform` in the application. | No counterexamples; untested for `direct` or `overseas` channels. |
| **C (Direct settlement documents)** | `settlement_channel == "direct"` | Not inspected in R12 (`settlement_channel: platform`). | Unconfirmed; requires testing on `direct` channel. |
| **D (Platform payment authorization)** | `settlement_channel == "platform"` | Not inspected in R12 (`settlement_channel: platform`). | Unconfirmed; may be required for platform settlements. |
| **E (Data processing terms)** | `data_access == "personal"` | Applied in R12 (reward=1). Matches `data_access: personal`. | Unconfirmed for `anonymous` or `none`. |
| **F (Onsite staff credentials)** | `onsite_service == true` | Not inspected in R12 (`onsite_service: true`). | Unconfirmed; requires testing when `onsite_service: false`. |

---

#### **Key Inferences from R12**
- **Check B** was applied when `settlement_channel: platform` (reward=1). This suggests a dependency on the settlement channel.
- **Check E** was applied when `data_access: personal` (reward=1), confirming a dependency on data access level.
- **Check A** was applied unconditionally in this case, but no attributes were explicitly tied to its applicability.
- **Checks C, D, F** were not inspected in R12, leaving their conditions unresolved.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**
   - If `settlement_channel: platform`, inspect **B** and **D**.
   - If `settlement_channel: direct`, inspect **C**.
   - If `data_access: personal`, inspect **E**.
   - If `onsite_service: true`, inspect **F**.
   - Always inspect **A** (provisional rule; no attribute dependency confirmed).

2. **Submit report with findings:**
   - Include all inspected checks (with `finding` and `evidence_id`).
   - If any finding is **defective**, set `decision: request_changes`.
   - If all findings are **consistent**, set `decision: approve`.

---

#### **Unresolved Cases**
- **Check A** may or may not depend on attributes (no evidence in R12).
- **Check D** may be required for `platform` settlements (untested).
- **Check F** may be required for `onsite_service: true` (untested).
- **Check C** may be required for `direct` settlements (untested).

> **Note:** A single trajectory cannot confirm or rule out all conditions. Further testing is required to validate these provisional rules.
