---
name: multi-select-pr04-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicable Checks and Conditions
1. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access` is **not** `"none"` (i.e., `"anonymous"` or `"personal"`).  
   - **Observation**: In trajectory **R16**, `data_access` was `"anonymous"`, and the check was applicable (reward `1`).  
   - **Evidence**: `E` was inspected and found `"consistent"` with terms present (`purpose_limitation`, `access_control`, `deletion`).  

2. **Check A (Entity identity)**  
   - **Unresolved condition**: No clear dependency on public attributes.  
   - **Observation**: Inspected in **R16** but no attributes (e.g., `supplier_name`, `credential_name`) are defined in the public attribute schema.  
   - **Note**: Requires further data to determine if it is always required or tied to specific attributes.  

3. **Check B (Account ownership)**  
   - **Unresolved condition**: No clear dependency on public attributes.  
   - **Observation**: Inspected in **R16** but no attributes (e.g., `applicant_entity_id`, `account_owner_entity_id`) are part of the public schema.  
   - **Note**: Requires further data to determine if it is always required or tied to specific attributes.  

4. **Checks C, D, F**  
   - **Unresolved**: No evidence in **R16** or other trajectories to infer conditions.  

---

#### Procedure for Applying Rules
1. **Inspect Check E** if `data_access` is `"anonymous"` or `"personal"`.  
   - Use `inspect(application_id, "E")` and include findings in the report.  

2. **Inspect Checks A and B** if additional attributes (not in the public schema) are relevant.  
   - **Limitation**: Current policy does not tie these checks to public attributes; further trajectories are needed.  

3. **Submit Report**:  
   - Include only applicable checks with their `finding` and `evidence_id`.  
   - Use `submit_report(application_id, report)` with `decision: "approve"` if all applicable checks are `"consistent"`.  

---

#### Unresolved Cases
- **Checks A, B, C, D, F**: No sufficient evidence to define their conditions.  
- **Example**: In **R16**, checks A and B were performed, but their conditions cannot be inferred from public attributes alone.  

---

#### Key Constraints
- **No single example defines a rule** (e.g., `data_access` ≠ `"none"` → Check E).  
- **Preserve alternative explanations** for unresolved checks.  
- **Avoid assumptions** about attributes not explicitly tied to checks (e.g., `supplier_name`, `entity_id`).  

**Cited Trajectory**: R16 (steps 1–4).
