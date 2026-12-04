---
name: multi-select-pr09-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules (from Trajectory R01)**

1. **Check E (Data processing terms):**  
   - **Applies when** `data_access` is **personal**.  
   - **Evidence:** In R01, `data_access: "personal"` and Check E was applicable (reward = 1).  
   - **Unresolved:** No data on `data_access: "none"` or `"anonymous"` to confirm if Check E is required in those cases.

2. **Check A (Entity identity):**  
   - **Applies unconditionally** (no attributes tested).  
   - **Evidence:** Check A was applicable in R01, but no attributes (e.g., `supplier_tier`, `settlement_region`) were linked to its applicability.  
   - **Unresolved:** No evidence to confirm if Check A is required for all applications or only under specific conditions.

3. **Check B (Account ownership):**  
   - **Applies unconditionally** (no attributes tested).  
   - **Evidence:** Check B was applicable in R01, but no attributes (e.g., `supplier_tier`, `settlement_channel`) were linked to its applicability.  
   - **Unresolved:** No data to determine if Check B depends on attributes like `supplier_tier` or `settlement_channel`.

---

#### **Untested Checks (No Evidence in R01)**  
- **Check C (Direct settlement documents):**  
  - **Possibility:** May depend on `settlement_region` or `settlement_channel`.  
  - **Unresolved:** Not inspected in R01; no data to confirm or rule out dependencies.

- **Check D (Platform payment authorization):**  
  - **Possibility:** May depend on `settlement_channel` (e.g., `platform`).  
  - **Unresolved:** Not inspected in R01; no data to confirm or rule out dependencies.

- **Check F (Onsite staff credentials):**  
  - **Possibility:** May depend on `onsite_service` (e.g., `true`).  
  - **Unresolved:** In R01, `onsite_service: false`, but Check F was not inspected. No data to confirm if it is required when `onsite_service: true`.

---

#### **Procedure for Applying Rules**  
1. **Inspect Check E** if `data_access` is **personal**.  
2. **Inspect Check A** and **Check B** unconditionally.  
3. **For other checks (C, D, F):**  
   - Use the observed attributes (e.g., `settlement_channel: "platform"`, `onsite_service: false`) to hypothesize dependencies, but **do not assume applicability** without further evidence.  
   - Example: If `settlement_channel: "platform"`, consider Check D; if `onsite_service: true`, consider Check F.  

#### **Submission Guidelines**  
- Include **only checks with confirmed applicability** (e.g., E, A, B in R01).  
- If any applicable check has a **defective finding** (e.g., `finding: "inconsistent"`), submit `request_changes`.  
- **Do not include untested checks** (C, D, F) unless their applicability is confirmed by attributes and prior inspections.

---

#### **Caveats**  
- A single trajectory (R01) cannot establish **always/never** rules.  
- Alternative explanations exist (e.g., Check A/B might depend on unobserved attributes).  
- **Preserve uncertainty** for untested checks; avoid assuming their applicability.  

**Trajectory Reference:** R01 (steps 1–4).
