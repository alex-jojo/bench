

# Supplier Application Review Skill

## Applicability Rules

### Confirmed Rules
1. **Check C (Direct settlement documents)**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Evidence:** Confirmed in R03, R05, R16, R19.  
   - **Does not apply when:** `settlement_channel == "platform"` (R05, R16).  

2. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service == true`  
   - **Evidence:** Confirmed in R03, R05, R07, R19.  
   - **Does not apply when:** `onsite_service == false` (R07, R19).  

3. **Check E (Data processing terms)**  
   - **Applies when:** `data_access == "personal"` or `data_access == "anonymous"`  
   - **Evidence:** Confirmed in R03, R05, R16, R19.  
   - **Does not apply when:** `data_access == "none"` (R03, R16).  

4. **Check D (Platform payment authorization)**  
   - **Applies when:** `settlement_channel == "platform"`  
   - **Evidence:** Confirmed in R05, R19.  
   - **Does not apply when:** `settlement_channel == "direct"` (R05, R16).  

---

### Unresolved Rules
1. **Check A (Entity identity)**  
   - **Observation:** Applied in R01, R02, R03, R06, R07, R17, R19.  
   - **Unresolved:** No public attribute dependency confirmed. May apply unconditionally or depend on `supplier_tier`, `data_access`, or other attributes.  

2. **Check B (Account ownership)**  
   - **Observation:** Applied in R01, R02, R03, R06, R07, R17, R19.  
   - **Unresolved:** No public attribute dependency confirmed. May apply unconditionally or depend on `supplier_tier`, `data_access`, or other attributes.  

3. **Check C (Direct settlement documents)**  
   - **Unresolved:** No evidence for `settlement_channel == "platform"` or `settlement_region == "overseas"` applicability.  

4. **Check D (Platform payment authorization)**  
   - **Unresolved:** No evidence for `settlement_channel == "direct"` applicability.  

5. **Check E (Data processing terms)**  
   - **Unresolved:** No evidence for `data_access == "none"` inapplicability.  

---

## Procedure for Applying Rules

### Step-by-Step Decision Process
1. **Identify Public Attributes**  
   Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.

2. **Determine Applicable Checks**  
   - **Always inspect:**  
     - **Check A** and **Check B** (no attribute dependency confirmed; apply unconditionally).  
   - **Conditional inspection:**  
     - **Check C** if `settlement_channel == "direct"`.  
     - **Check D** if `settlement_channel == "platform"`.  
     - **Check E** if `data_access == "personal"` or `data_access == "anonymous"`.  
     - **Check F** if `onsite_service == true`.  

3. **Execute Inspections**  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Record `finding` and `evidence_id` from successful inspections.  

4. **Submit Report**  
   - Include all applicable checks with their findings and evidence IDs.  
   - **Decision:**  
     - `approve` if all findings are consistent.  
     - `request_changes` if any finding is defective (e.g., `subject_identity_mismatch`, `account_owner_mismatch`).  

---

## Unresolved Cases

- **Check A and B:** No attribute dependency confirmed; may apply unconditionally or depend on `supplier_tier`, `data_access`, or other attributes.  
- **Check C:** No evidence for `settlement_channel == "platform"` or `settlement_region == "overseas"` applicability.  
- **Check D:** No evidence for `settlement_channel == "direct"` applicability.  
- **Check E:** No evidence for `data_access == "none"` inapplicability.  

---

## Notes

- **Single-Trajectory Limitations:** Rules for Check A, B, C, D, and E remain provisional due to insufficient data.  
- **No Always/Never Rules:** A single example cannot establish universal applicability.  
- **Focus on Confirmed Rules:** Apply confirmed rules for Check C, D, E, and F based on public attributes.  

**Citations:**  
- R03, R05, R07, R16, R19 for confirmed rules.  
- R01, R02, R06, R17 for unresolved rules.