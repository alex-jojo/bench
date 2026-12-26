---
name: multi-select-pr06-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory R06**
Based on the single successful inspection episode (R06) and its attributes, the following provisional rules are inferred. These are not definitive but reflect the observed conditions and the policy constraint that each check depends on **at most two public attributes**.

---

#### **Check A: Entity identity**
- **Observation**: Applied in R06 (reward = 1).
- **Attribute Link**: No explicit attribute dependency observed in this case. May be **always required**, but **unconfirmed** due to lack of counterexamples.
- **Unresolved**: Requires further data to confirm if it is always required or depends on attributes like `supplier_tier` or `data_access`.

---

#### **Check B: Account ownership**
- **Observation**: Applied in R06 (reward = 1) with `supplier_tier = premium`.
- **Attribute Link**: Possibly required when `supplier_tier = premium` (only observed case). However, **unconfirmed** if this is a general rule or coincidental.
- **Unresolved**: No data on whether this check applies to `supplier_tier = standard` or other attributes.

---

#### **Check C: Direct settlement documents**
- **Observation**: Applied in R06 (reward = 1) with `settlement_channel = direct`.
- **Attribute Link**: **Required when `settlement_channel = direct`**.
- **Confirmed**: This is the only observed case, but aligns with the check’s purpose (direct settlement documentation).

---

#### **Check D: Platform payment authorization**
- **Observation**: Not inspected in R06.
- **Attribute Link**: Likely **required when `settlement_channel = platform`** (inverse of Check C), but **unconfirmed**.
- **Unresolved**: No evidence from this episode.

---

#### **Check E: Data processing terms**
- **Observation**: Applied in R06 (reward = 1) with `data_access = personal`.
- **Attribute Link**: **Required when `data_access = personal`**.
- **Confirmed**: Matches the check’s focus on data access terms (purpose limitations, access controls, deletion).

---

#### **Check F: Onsite staff credentials**
- **Observation**: Not inspected in R06 (no reward or evidence).
- **Attribute Link**: Likely **required when `onsite_service = true`** (inverse of this case, where `onsite_service = false`).
- **Unresolved**: No evidence from this episode.

---

### **Procedure for Applying Rules**
1. **Identify Public Attributes**: For a new application, extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.
2. **Map to Applicable Checks**:
   - **Check C**: If `settlement_channel = direct`, inspect.
   - **Check E**: If `data_access = personal`, inspect.
   - **Check F**: If `onsite_service = true`, inspect.
   - **Check B**: If `supplier_tier = premium`, inspect (provisional).
   - **Check A**: Always inspect (provisional, pending confirmation).
   - **Check D**: If `settlement_channel = platform`, inspect (provisional).
3. **Inspect and Submit**:
   - Use `inspect(application_id, check_id)` for each applicable check.
   - Submit a report with findings and evidence IDs. If any finding is defective (e.g., `account_owner_mismatch`), set `decision = "request_changes"`.

---

### **Unresolved Cases**
- **Check A and B**: Require additional data to confirm if they are always required or tied to specific attributes.
- **Check D and F**: No evidence from this episode; provisional rules are speculative.

---

### **Citations**
- **R06**: Trajectory ID with observed checks and attributes.
- **Step 1 (Check B)**: `supplier_tier = premium`, reward = 1.
- **Step 2 (Check C)**: `settlement_channel = direct`, reward = 1.
- **Step 3 (Check E)**: `data_access = personal`, reward = 1.
- **Step 4 (Check A)**: `applicant_name = credential_name`, reward = 1.
