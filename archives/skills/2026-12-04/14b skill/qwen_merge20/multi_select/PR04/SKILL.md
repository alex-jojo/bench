

# Supplier Application Review Skill (PR04)

## Applicability Rules

| **Check** | **Applicable Conditions** | **Evidence** | **Unresolved Cases** |
|----------|---------------------------|--------------|----------------------|
| **A (Entity identity)** | **Unresolved** (No attribute correlation identified) | Applied in multiple cases (R01, R02, R04, R10, R14, R18) with reward=1, but no attribute dependency. | Requires further data to determine if it depends on `supplier_tier`, `data_access`, or is always required. |
| **B (Account ownership)** | **Unresolved** (No attribute correlation identified) | Applied in multiple cases (R01, R02, R04, R10, R14, R18) with reward=1, but no attribute dependency. | Requires further data to determine if it depends on `supplier_tier`, `data_access`, or is always required. |
| **C (Direct settlement documents)** | **`settlement_channel == "direct"`** | Confirmed in R01, R02, R03, R05, R12, R13, R15, R17, R20 (reward=1). | **Conflict**: R04 claims `settlement_channel: direct` → reward=0 (inapplicable), but this contradicts other sources. |
| **D (Platform payment authorization)** | **`settlement_channel == "platform"`** | Confirmed in R05, R13, R18, R20 (reward=1). | Unresolved: Not tested in R01–R04, R06–R09, R11–R12, R14–R16, R19. |
| **E (Data processing terms)** | **`data_access == "personal"` or `"anonymous"`** | Confirmed in R01, R02, R03, R05, R13, R15, R17, R19, R20 (reward=1). | **Unconfirmed**: No evidence for `data_access == "none"` (R04, R06, R09, R16, R18). |
| **F (Onsite staff credentials)** | **`onsite_service == true`** | Confirmed in R05, R07, R12, R13, R15, R17, R18, R20 (reward=1). | **Unconfirmed**: No evidence for `onsite_service == false` (R01–R04, R06–R09, R11–R12, R14–R16, R19). |

---

## Procedure for Applying Rules

1. **Inspect checks based on attributes**:
   - **Check C**: If `settlement_channel == "direct"`, inspect.  
   - **Check D**: If `settlement_channel == "platform"`, inspect.  
   - **Check E**: If `data_access == "personal"` or `"anonymous"`, inspect.  
   - **Check F**: If `onsite_service == true`, inspect.  
   - **Check A and B**: **Always inspect** due to unresolved conditions (R01–R04, R06–R10, R12–R18, R20).  

2. **Handle unresolved checks**:
   - **Check C**: If `settlement_channel == "platform"` (R04 conflict), inspect.  
   - **Check A/B**: Inspect unconditionally.  
   - **Check D/E/F**: Skip if conditions not met (e.g., `settlement_channel != "platform"`, `data_access == "none"`, `onsite_service == false`).  

3. **Submit report**:
   - Include findings and evidence IDs for **all applicable checks**.  
   - Use `submit_report(application_id, report)` with:  
     - **decision**: `approve` if all findings are "consistent".  
     - **decision**: `request_changes` if any applicable finding is "defective" (e.g., `data_terms_missing`, `account_owner_mismatch`).  
   - **Include all applicable checks** even if a defect is found (R01, R02, R04, R10, R12, R14, R18, R20).  

---

## Submission Decision Logic

- **Approve** if:  
  - All applicable checks are "consistent" (e.g., `document_valid`, `terms_present`, `credential_valid`).  
- **Request changes** if:  
  - Any applicable check has a "defective" finding (e.g., `document_invalid`, `terms_missing`, `credential_invalid`).  
- **Include all applicable checks** in the report (e.g., C, E, F if conditions met; A, B unconditionally).  

---

## Unresolved Cases

1. **Check A and B**:  
   - **No attribute correlation** confirmed (R01–R04, R06–R10, R12–R18, R20).  
   - **Possibility**: Always required, or dependent on unobserved attributes (e.g., `supplier_tier`, `data_access`).  

2. **Check C**:  
   - **Conflict**: R04 claims `settlement_channel: direct` → reward=0 (inapplicable), but other sources confirm applicability.  
   - **Unconfirmed**: Applicability when `settlement_channel: platform` (R04, R06, R09, R11, R16, R19).  

3. **Check D**:  
   - **Unconfirmed**: No evidence of applicability when `settlement_channel: platform` (R01–R04, R06–R09, R11–R12, R14–R16, R19).  

4. **Check E**:  
   - **Unconfirmed**: No evidence for `data_access: none` (R04, R06, R09, R16, R18).  

5. **Check F**:  
   - **Unconfirmed**: No evidence for `onsite_service: false` (R01–R04, R06–R09, R11–R12, R14–R16, R19).  

---

## Citations

- **Check C**: R01, R02, R03, R05, R12, R13, R15, R17, R20 (reward=1).  
- **Check D**: R05, R13, R18, R20 (reward=1).  
- **Check E**: R01, R02, R03, R05, R13, R15, R17, R19, R20 (reward=1).  
- **Check F**: R05, R07, R12, R13, R15, R17, R18, R20 (reward=1).  
- **Check A/B**: R01–R04, R06–R10, R12–R18, R20 (reward=1).  

---

## Notes

- **Conflict in Check C**: R04 may be an outlier or error; other sources confirm `settlement_channel: direct` → applicable.  
- **Unresolved checks (A/B/D/E/F)**: Require additional data to confirm attribute dependencies or always/never rules.  
- **Defective findings**: Do not negate applicability (e.g., Check E with `data_terms_missing` still requires inspection).  
- **Budget constraint**: Use ≤12 calls (including submission). Prioritize checks with established rules (C, D, E, F) first.