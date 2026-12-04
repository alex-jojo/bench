---
name: multi-select-pr04-r11
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observations (Trajectory R11)**

1. **Check F (Onsite Staff Credentials)**  
   - **Observation**: Applicable when `onsite_service` is **true**.  
   - **Evidence**: In this case, `onsite_service: true` (from the application profile). The check was inspected and rewarded (1), indicating it applies under this condition.  
   - **Unresolved**: No other conditions (e.g., `supplier_tier` or `data_access`) were tested for this check.

2. **Check A (Entity Identity)**  
   - **Observation**: Applicable in this case (reward 1).  
   - **Unresolved**: The rule is unclear. The public attributes (e.g., `supplier_name`, `supplier_tier`) do not directly map to the material facts (e.g., `credential_name`). This may depend on a hidden attribute or a fixed requirement.

3. **Check B (Account Ownership)**  
   - **Observation**: Applicable in this case (reward 1).  
   - **Unresolved**: The rule is unclear. The public attributes do not include `applicant_entity_id` or `account_owner_entity_id`, which were used in the inspection. This may indicate a fixed requirement or a dependency on unobserved attributes.

4. **Checks C, D, E**  
   - **Untested**: Not inspected in this trajectory. No evidence for applicability rules.

---

#### **Untested Possibilities vs. Ruled-Out Cases**

- **Untested**:  
  - Whether checks A/B depend on `supplier_tier: premium` (as in this case).  
  - Whether checks C/D/E depend on `settlement_region` or `data_access`.  

- **Ruled Out**:  
  - No evidence that checks A/B are conditional on `settlement_channel` or `data_access`.  
  - No evidence that checks C/D/E are required when `onsite_service: false`.

---

#### **Procedure for Future Applications**

1. **Determine Applicable Checks**  
   [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of checks to inspect]

2. **Inspect Check F** if `onsite_service: true` (as determined by the shared skill).  
   - Use `inspect(application_id, "F")` and include findings in the report.  

3. **Inspect Checks A and B** as determined by the shared skill (which may be unconditional or conditional on `supplier_tier`).  
   - Note: This may be a fixed requirement or depend on unobserved attributes.  

4. **Inspect Checks C, D, E** only if the shared skill indicates applicability (e.g., `settlement_region: overseas` or `data_access: personal`).  

5. **Submit Report** with only applicable checks (e.g., A, B, F here) and a `request_changes` decision if any finding is defective (e.g., F's `onsite_qualification_invalid`).  

---

#### **Limitations**  
- Only one trajectory is available; rules for A/B/C/D/E remain unresolved.  
- No evidence of interactions between attributes (e.g., `supplier_tier` + `onsite_service`).  
- Material validity (e.g., `qualification_valid: false`) does not affect applicability (only findings).  

**Cite**: Trajectory R11, steps 1–3.
