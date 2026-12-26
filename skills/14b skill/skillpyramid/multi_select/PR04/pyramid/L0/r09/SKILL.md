---
name: multi-select-pr04-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
From the observed trajectory **R09**, the following rules are inferred for checks **C** and **F**. Rules for **A**, **B**, **D**, and **E** remain unresolved due to insufficient evidence.

---

#### **Check C: Direct settlement documents**
- **Applies when**: `settlement_channel == "direct"`
- **Evidence**: In **R09**, the check was successful (reward = 1) for application `P1` where `settlement_channel` was `"direct"`. The check verifies documents for direct payments, aligning with the channel type.

---

#### **Check F: Onsite staff credentials**
- **Applies when**: `onsite_service == true`
- **Evidence**: In **R09**, the check was **not applicable** (reward = 0) for application `P1` where `onsite_service` was `false`. This implies the check is only required when onsite services are mandated.

---

#### **Unresolved Checks**
- **A (Entity identity)**: No clear dependency on the five attributes. The check passed in **R09** but no attribute (e.g., `supplier_name`) was explicitly tied to its applicability.
- **B (Account ownership)**: Similarly, no attribute links to this check’s applicability in the observed data.
- **D (Platform payment authorization)**: Not inspected in **R09**; no evidence for conditions.
- **E (Data processing terms)**: Not inspected in **R09**; no evidence for conditions.

---

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel == "direct"`.
2. **Inspect Check F** if `onsite_service == true`.
3. **For other checks (A, B, D, E)**: 
   - No rules are currently known. These checks may be required under conditions not observed in **R09** (e.g., different attribute combinations or material defects). Further data is needed to determine their applicability rules.

---

#### **Reporting**
- Include only checks with confirmed applicability (e.g., **C** and **F** in this case).
- Use findings and evidence IDs from successful inspections.
- Submit `approve` if all applicable checks are consistent; otherwise, `request_changes`.

---

#### **Limitations**
- This skill is provisional and based on **one trajectory**. A single example cannot establish universal rules.
- Unresolved checks (A, B, D, E) may require additional observations to determine their conditions.
