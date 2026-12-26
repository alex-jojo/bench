---
name: multi-select-pr08-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R03)**
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Observation:** In R03, `settlement_channel` was "direct", and Check C was inspected with a "consistent" finding.  
   - **Evidence:** Trajectory R03, step 3 (`observation.reward == 1`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Observation:** In R03, `onsite_service` was "false", and Check F was not inspected.  
   - **Evidence:** Trajectory R03, no inspection for F (unobserved).

3. **Check B (Account ownership)**  
   - **Applies when:** `settlement_channel == "direct"` (tentative)  
   - **Observation:** In R03, `settlement_channel` was "direct", and Check B was inspected with a "consistent" finding.  
   - **Unresolved:** No counterexamples; requires more data to confirm dependency on `settlement_channel`.

4. **Check A (Entity identity)**  
   - **Applies when:** Always (tentative)  
   - **Observation:** In R03, Check A was inspected with a "consistent" finding.  
   - **Unresolved:** No attributes explicitly tied to this check; requires more data.

5. **Check E (Data processing terms)**  
   - **Applies when:** `data_access != "none"` (tentative)  
   - **Observation:** In R03, `data_access` was "none", and Check E was not inspected.  
   - **Unresolved:** No direct evidence; inferred from absence of inspection.

6. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"` (tentative)  
   - **Observation:** Not inspected in R03 (no evidence).  
   - **Unresolved:** No data to confirm or refute.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes:**  
   - Use the five attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) to determine which checks apply.  
   - Example: If `settlement_channel == "direct"`, inspect Check C and B. If `onsite_service == true`, inspect Check F.  

2. **Submit report with findings:**  
   - Include only applicable checks (based on above rules).  
   - Use `submit_report` with findings and evidence IDs from inspections.  
   - Decision: `approve` if all applicable checks are "consistent"; `request_changes` if any finding is defective.  

3. **Preserve alternatives:**  
   - Rules for Checks A, D, E are provisional; require further validation.  
   - Do not assume universal applicability from a single example.  

---

#### **Unresolved Cases**
- **Check A:** No attribute explicitly tied to its applicability.  
- **Check D:** No evidence of applicability in R03.  
- **Check E:** Inferred from absence of inspection when `data_access == "none"`; requires confirmation.  

**Cite:** Trajectory R03 (steps 1–4) for observed conditions.
