

# Supplier Application Review Skill (PR08)

## Applicability Rules for Each Check

| **Check** | **Applicability Conditions** | **Evidence Summary** |
|----------|-------------------------------|------------------------|
| **A: Entity identity** | **Always required** (no attributes explicitly linked; reward=1 in R01, R02, R03, R06, R07, R18, R19). | Confirmed in multiple trajectories despite lack of attribute dependency. |
| **B: Account ownership** | **Required when `data_access` is `personal`** (R01, R05, R06, R17), **or possibly always required** (R02, R03, R06, R07, R18, R19). | Conflicts exist; requires further data to resolve. |
| **C: Direct settlement documents** | **Required when `settlement_channel` is `direct`** (R01, R03, R04, R05, R06, R07, R08, R10, R11, R12, R13, R14, R16, R17, R18, R19, R20). | Consistently confirmed across trajectories. |
| **D: Platform payment authorization** | **Required when `settlement_channel` is `platform`** (R01, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R16, R17, R18, R19, R20). | Consistently confirmed across trajectories. |
| **E: Data processing terms** | **Required when `data_access` is `personal` or `anonymous`** (R01, R04, R05, R06, R07, R08, R10, R11, R12, R13, R16, R17, R18, R19, R20). | Confirmed in multiple trajectories. |
| **F: Onsite staff credentials** | **Required when `onsite_service` is `true`** (R01, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R16, R17, R18, R19, R20). | Consistently confirmed across trajectories. |

---

## Unresolved Cases

1. **Check A**: No attribute dependency confirmed (e.g., `supplier_tier`, `supplier_name`). May be universally required or tied to unobserved conditions.
2. **Check B**: Conflicting evidence. Some sources suggest dependency on `data_access=personal`, others indicate it may be universally required.
3. **Check E**: No evidence for `data_access=none` (whether inapplicable or required).
4. **Check F**: No evidence for `onsite_service=false` (whether inapplicable or required under other conditions).
5. **Check C**: No evidence for `settlement_channel=platform` (whether inapplicable or required).
6. **Check D**: No evidence for `settlement_channel=direct` (whether inapplicable or required).

---

## Procedure for Applying Rules

### Step 1: Determine Applicable Checks
Use the confirmed rules to select checks:
1. **Check C** if `settlement_channel == "direct"`.
2. **Check D** if `settlement_channel == "platform"`.
3. **Check E** if `data_access == "personal"` or `"anonymous"`.
4. **Check F** if `onsite_service == true`.
5. **Check A** and **Check B** are **always included** (based on R01–R20), but inspect with caution due to unresolved dependencies.

### Step 2: Perform Inspections
- Call `inspect(application_id, check_id)` for each applicable check.
- Record `finding` and `evidence_id` from the tool response.
- **Do not inspect inapplicable checks** (e.g., Check C for `settlement_channel=platform`).

### Step 3: Submit Report
- Include only applicable checks with their findings and evidence IDs.
- **Decision Logic**:
  - Use `approve` if all applicable checks are **consistent**.
  - Use `request_changes` if **any applicable check has a defective finding** (e.g., `direct_settlement_material_invalid`).

### Step 4: Handle Unresolved Cases
- For **Check A** and **Check B**, inspect unconditionally (as per R01–R20) unless new data contradicts.
- For **Check C**, **D**, **E**, **F**, defer to confirmed rules unless new data suggests alternative conditions.

---

## Notes

- **Conflicting Rules**: 
  - Check B may depend on `data_access=personal` (R01, R05, R17) or be universally required (R02, R03). Further data is needed to resolve.
- **Single-Trajectory Limitations**: Rules are provisional and require validation across multiple applications.
- **Material Validity**: A defective material (e.g., invalid signature) does not negate applicability (reward remains 1 for valid inspection).
- **Policy Compliance**: Follow the fixed policy strictly—do not assume rules not supported by evidence.

---

## Example from R01
- **Checks Applied**: A (reward=1), B (reward=1), C (reward=1), E (reward=1).
- **Defective Finding**: C (`direct_settlement_material_invalid`) → Decision: `request_changes`.
- **Unapplied Checks**: D (reward=0), F (reward=0).

---

**Cited Trajectories**: R01–R20 (observed conditions, rewards, and evidence IDs).