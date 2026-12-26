---
name: multi-select-pr03-r01
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Confirmed Rule
**Check D (Platform payment authorization)** applies **only when** `settlement_channel` is **"platform"**.  
- **Evidence**: In trajectory **R01**, when `settlement_channel` was **"direct"**, inspection of Check D returned **reward 0**, indicating inapplicability. This aligns with the check's name, which targets platform-specific authorization.

---

#### Unresolved Conditions (Based on Limited Data)
For the remaining checks (A–C, E–F), **no definitive rules** can be inferred from the single trajectory **R01**. However, observations and plausible inferences are noted below:

1. **Check A (Entity identity)**  
   - **Applied** in **R01** (reward 1).  
   - **Possible conditions**: No attributes clearly link to this check in the example. Could be **always required** or tied to `supplier_tier` (e.g., "premium") or `settlement_region` ("domestic").  
   - **Unresolved**: Requires more data to confirm dependency on attributes.

2. **Check B (Account ownership)**  
   - **Applied** in **R01** (reward 1).  
   - **Possible conditions**: May be **always required** or linked to `data_access` (e.g., "none" in R01).  
   - **Unresolved**: No attributes definitively rule out applicability.

3. **Check C (Direct settlement documents)**  
   - **Not inspected** in **R01**.  
   - **Possible conditions**: Might apply when `settlement_channel` is **"direct"** and `settlement_region` is **"domestic"** (as in R01).  
   - **Unresolved**: No evidence to confirm or refute this hypothesis.

4. **Check E (Data processing terms)**  
   - **Not inspected** in **R01**.  
   - **Possible conditions**: Likely required when `data_access` is **"personal"** or **"anonymous"** (since "none" in R01 may exempt it).  
   - **Unresolved**: No direct evidence from this trajectory.

5. **Check F (Onsite staff credentials)**  
   - **Not inspected** in **R01**.  
   - **Possible conditions**: Might apply when `onsite_service` is **true** (contrary to R01, where it was **false**).  
   - **Unresolved**: No data to confirm or deny.

---

#### Procedure for Applying Rules
1. **Check D**: Inspect only if `settlement_channel` is **"platform"**.  
2. **Other Checks (A–C, E–F)**:  
   - Inspect all checks **unless** specific attributes (e.g., `data_access` = "none", `onsite_service` = false) **explicitly rule them out** based on further evidence.  
   - **Do not assume** applicability from check names alone (e.g., Check A may not depend on `supplier_name`).  

#### Reporting
- Include **only** checks with confirmed applicability (e.g., Check D in platform cases).  
- For unresolved checks, **inspect them** to gather evidence but **do not assume** their applicability.  
- Use **request_changes** if any inspected check has a **defective finding** (e.g., inconsistent data).  

#### Limitations
- **Single-trajectory bias**: Rules derived from **R01** may not generalize.  
- **Unconfirmed dependencies**: For checks A–C, E–F, further data is required to establish attribute-based conditions.  

**Cited Trajectory**: R01 (steps 1–3).
