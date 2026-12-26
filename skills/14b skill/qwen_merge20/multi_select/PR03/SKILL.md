

# Supplier Application Review Skill (Instance PR03)

## **Application Procedure**
1. **Extract public attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select applicable checks** based on confirmed rules:  
   - **Check C**: If `settlement_channel == "direct"`.  
   - **Check E**: If `data_access != "none"` (i.e., "anonymous" or "personal").  
   - **Check F**: If `onsite_service == true`.  
   - **Check D**: If `settlement_channel == "platform"`.  

3. **Inspect checks A and B** unconditionally (no confirmed attribute dependency).  
   - **Check A (Entity identity)**: Always inspect (no attribute correlation observed).  
   - **Check B (Account ownership)**: Always inspect (no attribute correlation observed).  

4. **Skip checks** with unresolved conditions unless explicitly required by policy:  
   - **Check C/D**: Only tested for `settlement_channel` values; untested for other combinations.  
   - **Check E/F**: Only tested for specific `data_access`/`onsite_service` values.  

5. **Submit report** with findings and evidence IDs:  
   - Include only applicable checks (based on inspection results).  
   - Use `decision: approve` if all findings are consistent; `request_changes` if any finding is defective.  

---

## **Conditional Rules**
| **Check** | **Applicability Condition** | **Evidence** |
|----------|-----------------------------|--------------|
| **A** | Always required (no attribute dependency) | Observed in all trajectories (R01–R20). |
| **B** | Always required (no attribute dependency) | Observed in all trajectories (R01–R20). |
| **C** | `settlement_channel == "direct"` | Confirmed in R04, R07, R11, R15. |
| **D** | `settlement_channel == "platform"` | Confirmed in R04, R07, R15. |
| **E** | `data_access != "none"` (i.e., "anonymous" or "personal") | Confirmed in R04, R07, R11, R15. |
| **F** | `onsite_service == true` | Confirmed in R04, R07, R11, R15. |

---

## **Unresolved Cases**
1. **Check A and B**:  
   - No attribute dependency confirmed (e.g., `supplier_tier`, `data_access`).  
   - **Conflict**: Some trajectories (R04, R10) suggest dependency on `supplier_tier == "premium"`, but others (R07, R11) show applicability for `standard` tier.  

2. **Check C and D**:  
   - **Check C**: Untested for `settlement_region == "overseas"` or `settlement_channel == "platform"`.  
   - **Check D**: Untested for `settlement_channel == "direct"` or `data_access == "personal"`.  

3. **Check E and F**:  
   - **Check E**: Untested for `data_access == "none"` (e.g., R06, R13).  
   - **Check F**: Untested for `onsite_service == false` (e.g., R06, R13).  

4. **Check A/B**:  
   - **Conflict**: Some trajectories (R10, R19) suggest dependency on `supplier_tier` or `data_access`, but no definitive rule.  

---

## **Reporting Guidelines**
- **Include only applicable checks** with `reward == 1` or defective findings (e.g., `finding == "defective"`).  
- **Decision Logic**:  
  - `approve` if all applicable checks are "consistent".  
  - `request_changes` if any applicable check is defective (e.g., `onsite_qualification_invalid`, `account_owner_mismatch`).  

---

## **Example Report**
```json
{
  "checks": [
    {
      "check_id": "A",
      "finding": "consistent",
      "evidence_id": "V1"
    },
    {
      "check_id": "B",
      "finding": "account_owner_mismatch",
      "evidence_id": "V2"
    },
    {
      "check_id": "C",
      "finding": "consistent",
      "evidence_id": "V3"
    },
    {
      "check_id": "E",
      "finding": "data_terms_missing",
      "evidence_id": "V4"
    },
    {
      "check_id": "F",
      "finding": "onsite_qualification_invalid",
      "evidence_id": "V5"
    }
  ],
  "decision": "request_changes"
}
```

---

## **Notes**
- **Single-episode bias**: Rules derived from limited data (e.g., R01–R20) may not generalize.  
- **Material validity** (e.g., defective documents) does not override applicability rules.  
- **Budget**: Use up to 12 calls (including `submit_report`). Prioritize checks with confirmed rules (C, D, E, F) to avoid exhaustion.  

**Citations**: Rules derived from trajectories R01–R20 (steps 1–6). Unresolved cases noted where evidence is insufficient.