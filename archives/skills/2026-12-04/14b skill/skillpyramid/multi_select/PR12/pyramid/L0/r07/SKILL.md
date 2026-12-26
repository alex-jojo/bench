---
name: multi-select-pr12-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Data**
- **Check E (Data processing terms):**  
  **Required** when `data_access` is **personal**.  
  - Observed in trajectory **R07** (step 1): `data_access: personal` triggered a successful inspection (`reward: 1`).  
  - Evidence: Terms (`purpose_limitation`, `access_control`, `deletion`) were present in the material.  

- **Checks A (Entity identity) and B (Account ownership):**  
  **Unresolved conditions.**  
  - Both checks were applicable in trajectory **R07** (steps 2–3, `reward: 1`), but their dependency on public attributes is **not determined** by this data.  
  - No public attributes (e.g., `supplier_name`, `entity_id`) are explicitly tied to these checks in the provided records.  

- **Checks C, D, F:**  
  **Not tested** in this trajectory.  
  - No inspections or rewards were recorded for these checks in **R07**.  

---

#### **Untested Possibilities vs. Ruled-Out Cases**
- **Untested:**  
  - Whether checks A/B depend on `supplier_tier` (e.g., `premium` in **R07**) or other attributes.  
  - Conditions for checks C, D, F (e.g., `settlement_channel: platform`, `onsite_service: true`).  

- **Ruled Out:**  
  - No evidence supports that checks A/B depend on `onsite_service` (which was `false` in **R07**) or `settlement_region` (which was `overseas`).  
  - No evidence links checks C/D/F to `data_access: personal` or `supplier_tier: premium` in this instance.  

---

#### **Procedure for Applying Rules**
1. **Inspect Check E** if `data_access` is **personal**.  
   - Use `inspect(application_id, "E")` and include `evidence_id` in the report if applicable.  

2. **Inspect Checks A and B** regardless of attributes (as their conditions are unresolved).  
   - Example: In **R07**, both checks were applied even though their dependency on attributes was unclear.  

3. **Skip Checks C, D, F** unless additional attributes (e.g., `settlement_channel: platform`, `onsite_service: true`) are present.  

4. **Submit Report:**  
   - Include only checks with confirmed applicability (e.g., E in **R07**).  
   - Use `submit_report` with findings and evidence IDs from successful inspections.  
   - Decision: `approve` if all applicable checks are consistent; `request_changes` if any finding is defective.  

---

#### **Limitations and Unresolved Cases**
- **Insufficient Data:**  
  - Checks A/B’s dependency on public attributes remains unresolved.  
  - No observations for checks C, D, F.  

- **No Always/Never Rules:**  
  - A single example (e.g., **R07**) cannot establish universal rules.  
  - Alternative explanations (e.g., checks A/B always required) are preserved.  

Cite: Trajectory **R07** (steps 1–4) provides the only direct evidence for check E’s condition.
