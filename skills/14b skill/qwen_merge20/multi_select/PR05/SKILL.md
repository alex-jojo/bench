

# Supplier Application Review Skill (PR05)

## Applicability Rules

### Confirmed Rules
| Check ID | Condition | Evidence |
|----------|-----------|----------|
| **C** | `settlement_channel == "direct"` | Observed in R01, R03, R04, R07, R08, R11, R12, R14, R15, R16, R18, R19, R20 |
| **D** | `settlement_channel == "platform"` | Observed in R01, R03, R05, R06, R09, R11, R12, R14, R16, R17, R18, R19 |
| **E** | `data_access == "personal"` | Observed in R03, R06, R07, R08, R09, R11, R12, R14, R15, R16, R18, R19 |
| **F** | `onsite_service == true` | Observed in R03, R05, R06, R07, R09, R11, R12, R14, R15, R16, R18, R19 |

### Unresolved Rules
| Check ID | Status | Notes |
|----------|--------|-------|
| **A** | Unresolved | Applied in R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20 but no attribute dependency confirmed. May be always required or depend on `supplier_tier` or `data_access`. |
| **B** | Unresolved | Applied in R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20 but no attribute dependency confirmed. May be always required or depend on `supplier_tier` or `data_access`. |

## Procedure

### Step 1: Identify Public Attributes
Extract the following attributes from the application:
- `settlement_region`
- `settlement_channel`
- `data_access`
- `onsite_service`
- `supplier_tier`

### Step 2: Select Applicable Checks
Based on confirmed rules:
- **Check C**: If `settlement_channel == "direct"`
- **Check D**: If `settlement_channel == "platform"`
- **Check E**: If `data_access == "personal"`
- **Check F**: If `onsite_service == true`

For unresolved checks:
- **Check A** and **Check B**: Inspect unconditionally (tentative) unless evidence rules them out.

### Step 3: Inspect Checks
Use the `inspect(application_id, check_id)` tool for each applicable check. Record findings and evidence IDs.

### Step 4: Submit Report
- Include only checks with confirmed applicability (from Step 2).
- Use `submit_report(application_id, report)` with:
  - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id`.
  - `decision`: `"approve"` if all applicable checks are consistent; `"request_changes"` if any applicable check has a defective finding.

### Step 5: Handle Edge Cases
- **Mutually Exclusive Checks**: 
  - **C** and **D** are mutually exclusive (only one applies per application).
  - **E** applies only when `data_access == "personal"`; not applicable for `"none"` or `"anonymous"`.
  - **F** applies only when `onsite_service == true`; not applicable for `"false"`.

- **Unresolved Checks (A, B)**: 
  - Include in report if applied in trajectory, but note unresolved status.
  - Do not assume always/never rules without further data.

## Unresolved Cases
- **Check A** and **Check B**: No definitive attribute dependency established. May depend on `supplier_tier` or `data_access` but requires more data.
- **Check E**: Unconfirmed behavior for `data_access == "none"` or `"anonymous"`.
- **Check F**: Unconfirmed behavior for `onsite_service == false`.

## Example Report
```json
{
  "checks": [
    {
      "check_id": "C",
      "finding": "consistent",
      "evidence_id": "V1"
    },
    {
      "check_id": "E",
      "finding": "consistent",
      "evidence_id": "V2"
    },
    {
      "check_id": "F",
      "finding": "onsite_qualification_invalid",
      "evidence_id": "V3"
    }
  ],
  "decision": "request_changes"
}
```

## Notes
- **Single Trajectory Limitation**: Rules are provisional and may require refinement with additional data.
- **Material Validity vs. Applicability**: A defective material (e.g., invalid certificate) can still earn a reward of 1 for applicability.
- **Policy Constraints**: Each check depends on at most two attributes. No assumption is made about checks based on names (e.g., Check C does not automatically apply to all "direct" settlements without evidence).