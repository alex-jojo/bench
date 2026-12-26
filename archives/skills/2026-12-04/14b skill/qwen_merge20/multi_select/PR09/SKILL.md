

# Supplier Application Review Skill (PR09)

## Application Procedure

1. **Identify Application Attributes**  
   Extract the five public attributes from the current application:  
   - `settlement_region` (domestic/overseas)  
   - `settlement_channel` (direct/platform)  
   - `data_access` (none/anonymous/personal)  
   - `onsite_service` (true/false)  
   - `supplier_tier` (standard/premium)  

2. **Determine Applicable Checks**  
   Use the following rules to select checks for inspection:  

3. **Inspect Applicable Checks**  
   Call `inspect(application_id, check_id)` for each applicable check. Record findings and evidence IDs.  

4. **Submit Report**  
   - Include **only applicable checks** with their findings and evidence IDs.  
   - Use `decision: "request_changes"` if **any applicable check has a defective finding** (e.g., `inconsistent`, `mismatch`).  
   - Use `decision: "approve"` if **all applicable checks are consistent**.  

---

## Conditional Rules

### Confirmed Rules (Supported by ≥3 Trajectories)
| Check ID | Applicability Condition | Evidence |
|----------|--------------------------|----------|
| **C** | `settlement_channel == "direct"` | R02, R06, R14 (reward=1 for direct, 0 for platform) |
| **D** | `settlement_channel == "platform"` | R02, R06, R14 (reward=1 for platform, 0 for direct) |
| **E** | `data_access == "personal"` | R02, R06, R10, R12, R14 (reward=1 for personal, 0 for none/anonymous) |
| **F** | `onsite_service == true` | R02, R06, R07, R14 (reward=1 for true, 0 for false) |

### Unresolved Rules (Require Further Data)
| Check ID | Hypothesized Condition | Evidence |
|----------|------------------------|----------|
| **A** | Always required | R01, R02, R06, R10, R12 (reward=1 in all cases, no attribute dependency) |
| **B** | `supplier_tier == "premium"` | R05, R18, R20 (reward=1 for premium, untested for standard) |
| **E** | `data_access == "anonymous"` | R10, R12, R14 (reward=1 for personal, untested for anonymous) |

### Ruled-Out Conditions
- **C** is **not required** when `settlement_channel == "platform"` (R06, R14).  
- **D** is **not required** when `settlement_channel == "direct"` (R06, R14).  
- **E** is **not required** when `data_access == "none"` (R06, R14).  
- **F** is **not required** when `onsite_service == false` (R06, R14).  

---

## Unresolved Cases

1. **Check A and B**:  
   - No attribute dependencies confirmed (always required vs. conditional).  
   - **Example**: R01, R02, R12 show A/B as required, but R19 shows A/B as required even with `data_access: anonymous`.  

2. **Check E for `data_access == "anonymous"`**:  
   - Some sources (R10, R12) suggest E applies to anonymous, others (R06, R14) suggest it does not.  

3. **Check B for `supplier_tier == "standard"`**:  
   - No evidence exists for standard tier (R05, R18, R20 only test premium).  

4. **Check D for `settlement_channel == "direct"`**:  
   - No data confirms applicability (R19 shows D as inapplicable for platform, but no direct test).  

5. **Check C for `settlement_region == "domestic"`**:  
   - R04 suggests C may apply to domestic direct, but untested.  

---

## Example Report Structure

```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "inconsistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```

---

## Notes

- **Single-Example Limitations**: Rules derived from a single trajectory (e.g., R05 for B) may not generalize.  
- **Material Validity ≠ Applicability**: A defective material (e.g., Check C's `direct_settlement_material_invalid`) can still earn a reward=1 if the check applies.  
- **Preserve Uncertainty**: Do not assume always/never rules for A, B, or E without explicit evidence.  

**Cited Trajectories**: R02, R06, R10, R12, R14, R19, R20.