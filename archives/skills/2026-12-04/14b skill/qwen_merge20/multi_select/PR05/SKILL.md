

# Supplier Application Review Skill (PR05)

## Applicability Rules

### Confirmed Conditions
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: Confirmed in R01, R03, R04, R05, R07, R08, R09, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Finding**: Document validity and issuer verification required.

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: Confirmed in R01, R02, R05, R06, R07, R08, R09, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Finding**: Authorization entity and signature verification required.

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Evidence**: Confirmed in R02, R03, R05, R06, R07, R08, R09, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Unresolved**: May also apply for `data_access == "anonymous"` (speculative; no evidence).

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: Confirmed in R01, R03, R04, R05, R06, R07, R08, R09, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Finding**: Employer and qualification validity required.

---

### Unresolved Conditions
- **Check A (Entity identity)**  
  - **Observation**: Applied in R01, R03, R06, R07, R09, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
  - **Unresolved**: No attribute dependency confirmed. May be **always required** or conditional on untested factors (e.g., `supplier_tier` or `data_access`).

- **Check B (Account ownership)**  
  - **Observation**: Applied in R01, R02, R03, R06, R07, R09, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
  - **Unresolved**: No attribute dependency confirmed. May be **always required** or conditional on untested factors (e.g., `supplier_tier` or `data_access`).

---

## Procedure for Applying Rules

### Step 1: Identify Application Attributes
Extract the following attributes from the current application:
- `settlement_region` (domestic/overseas)
- `settlement_channel` (direct/platform)
- `data_access` (none/anonymous/personal)
- `onsite_service` (true/false)
- `supplier_tier` (standard/premium)

---

### Step 2: Select Applicable Checks
Use the following conditions to determine which checks to inspect:

| Check | Condition | Evidence |
|-------|-----------|----------|
| **C** | `settlement_channel == "direct"` | Confirmed in 17 sources |
| **D** | `settlement_channel == "platform"` | Confirmed in 17 sources |
| **E** | `data_access == "personal"` | Confirmed in 17 sources |
| **F** | `onsite_service == true` | Confirmed in 17 sources |
| **A** | Always inspect (tentative) | 15 sources applied without attribute linkage |
| **B** | Always inspect (tentative) | 15 sources applied without attribute linkage |

---

### Step 3: Inspect and Report
1. **Call `inspect(application_id, check_id)`** for all applicable checks.
2. **Collect findings and evidence IDs** from successful inspections.
3. **Submit report** with:
   - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`.
   - `decision`: 
     - `approve` if all applicable checks are consistent.
     - `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`, `subject_identity_mismatch`).

---

## Unresolved Cases and Limitations

- **Check A and B**: No attribute dependency confirmed. Always inspect unless evidence rules them out. Requires further data to determine if they are always required or conditional.
- **Check E**: Speculative applicability for `data_access == "anonymous"` (no evidence in sources).
- **Single-Example Constraints**: Rules for A, B, and E are provisional. No definitive "always" or "never" rules can be established from this dataset.
- **Untested Combinations**:
  - Check D for `settlement_channel == "direct"` (no evidence).
  - Check E for `data_access == "anonymous"` (no evidence).
  - Check F for `onsite_service == false` (no evidence).

---

## Example Application

### Input Attributes
```json
{
  "settlement_channel": "direct",
  "data_access": "personal",
  "onsite_service": true
}
```

### Applicable Checks
- **C** (direct settlement documents)
- **E** (data processing terms)
- **F** (onsite staff credentials)
- **A** and **B** (always inspect tentatively)

### Report
```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "F", "finding": "onsite_qualification_invalid", "evidence_id": "V3"},
    {"check_id": "A", "finding": "subject_identity_mismatch", "evidence_id": "V4"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V5"}
  ],
  "decision": "request_changes"
}
```

---

## Notes
- **Budget Constraint**: Use the 12-call budget efficiently. Prioritize checks with confirmed conditions (C, D, E, F) before tentative ones (A, B).
- **Defective Material**: Inspections of defective material (e.g., invalid credentials) still count as valid inspections and may earn a reward of 1.
- **Validation Required**: This skill is provisional and requires further testing to confirm rules for A, B, and E.

**Cited Trajectories**: R01–R20 (steps and rewards).