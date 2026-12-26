

# Supplier Application Review Skill (PR10)

## Application Procedure

1. **Identify Public Attributes**  
   Extract the current application's public attributes:  
   - `settlement_region` (domestic/overseas)  
   - `settlement_channel` (direct/platform)  
   - `data_access` (none/anonymous/personal)  
   - `onsite_service` (true/false)  
   - `supplier_tier` (standard/premium)  

2. **Select Applicable Checks**  
   Apply the following rules to determine required checks:  

   | Check | Applicable When | Evidence |  
   |-------|------------------|----------|  
   | **A (Entity identity)** | Always required (tentative) | Observed in R01, R03, R05, R10, R11, R13, R17, R18, R19, R20 (no attribute dependency confirmed) |  
   | **B (Account ownership)** | Always required (tentative) | Observed in R01, R03, R05, R10, R11, R13, R17, R18, R19, R20 (no attribute dependency confirmed) |  
   | **C (Direct settlement documents)** | `settlement_channel == "direct"` | Confirmed in R06, R07, R08, R10, R12, R13, R16, R17, R18, R19 (R01–R05 untested) |  
   | **D (Platform payment authorization)** | `settlement_channel == "platform"` | Confirmed in R04, R15, R16, R17, R18, R19 (R01–R03 untested) |  
   | **E (Data processing terms)** | `data_access == "personal"` | Confirmed in R01, R07, R08, R10, R12, R13, R16, R17, R18, R19 (R02–R05 untested) |  
   | **F (Onsite staff credentials)** | `onsite_service == true` | Confirmed in R03, R07, R08, R10, R12, R13, R17, R18, R19 (R01–R02 untested) |  

3. **Inspect Checks**  
   For each applicable check, call `inspect(application_id, check_id)`. Record:  
   - `finding` (e.g., "consistent", "defective")  
   - `evidence_id` from the inspection result  

4. **Submit Report**  
   - Include all applicable checks with their findings and evidence IDs.  
   - Set `decision: "approve"` if all findings are "consistent".  
   - Set `decision: "request_changes"` if any finding is "defective".  
   - Use `submit_report(application_id, report)` to finalize.  

---

## Conditional Rules

### Confirmed Rules (≥2 Sources)
- **C (Direct settlement documents)**: Required if `settlement_channel == "direct"`  
- **D (Platform payment authorization)**: Required if `settlement_channel == "platform"`  
- **E (Data processing terms)**: Required if `data_access == "personal"`  
- **F (Onsite staff credentials)**: Required if `onsite_service == true`  

### Tentative Rules (1 Source + No Contradiction)
- **A (Entity identity)**: Always required (no attribute dependency confirmed)  
- **B (Account ownership)**: Always required (no attribute dependency confirmed)  

### Unresolved Cases
- **A/B**: No attribute dependency confirmed (e.g., `supplier_tier`, `data_access`)  
- **C/D/E/F**: No evidence for conditions outside confirmed rules (e.g., `settlement_channel == "platform"` for C, `data_access == "anonymous"` for E)  
- **Check E**: No evidence for `data_access == "none"` or `data_access == "anonymous"`  
- **Check D**: No evidence for `settlement_channel == "direct"`  

---

## Example Report Structure

```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "E", "finding": "defective", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```

---

## Key Constraints

- **Single Example Limitation**: Rules like "always required" for A/B are tentative and require validation.  
- **No Attribute Overlap**: No evidence confirms dependencies between checks and attributes like `supplier_tier` or `settlement_region`.  
- **Material Defects**: A defective material (e.g., invalid credential) does not negate a check's applicability but affects its `finding`.  

**Cite**: Synthesized from trajectories R01–R20 with confirmed rules and unresolved cases.