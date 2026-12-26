---
name: multi-select-pr02-r09
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Single Example, R09)
1. **Check A (Entity identity)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In R09, `supplier_tier` was "premium", and Check A was performed.  
   - **Unconfirmed**: No other examples exist to confirm this rule. Could also depend on `onsite_service` or `data_access`.

2. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel == "platform" AND onsite_service == true`  
   - **Observation**: In R09, both `settlement_channel` was "platform" and `onsite_service` was true. Check B was performed.  
   - **Unconfirmed**: Could also depend solely on `settlement_channel` or `supplier_tier`.

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: Not performed in R09 (channel was "platform").  
   - **Unconfirmed**: No evidence of applicability in this example.

4. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R09, `settlement_channel` was "platform", and Check D was performed.  
   - **Unconfirmed**: No other examples to validate this rule.

5. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R09, `data_access` was "personal", and Check E was performed.  
   - **Unconfirmed**: Could also depend on `supplier_tier` or `onsite_service`.

6. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R09, `onsite_service` was true, and Check F was performed.  
   - **Unconfirmed**: No other examples to confirm this rule.

---

#### Procedure for Applying Rules
1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select checks** based on the provisional rules above. For example:
   - If `settlement_channel == "platform"`, perform **Check D**.
   - If `data_access == "personal"`, perform **Check E**.
   - If `onsite_service == true`, perform **Check F**.

3. **Inspect checks** using `inspect(application_id, check_id)`. Record `finding` and `evidence_id` from the result.

4. **Submit report** with all applicable checks:
   - Include only checks that were successfully inspected (with `finding` and `evidence_id`).
   - If any check has a **defective finding** (e.g., `account_owner_mismatch`), set `decision: "request_changes"`.
   - Otherwise, set `decision: "approve"`.

---

#### Notes
- **Unconfirmed Conditions**: All rules are provisional and based on a single trajectory (R09). No evidence rules out alternative conditions (e.g., Check A might depend on `data_access` or `onsite_service`).
- **No Always/Never Rules**: A single example cannot establish universal applicability. For example, Check B might also apply to `settlement_channel == "direct"` or `supplier_tier == "standard"`.
- **Material Validity**: A defective material (e.g., mismatched entity IDs) can still earn a process reward (1) if the check is applicable.
