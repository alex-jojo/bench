

# Supplier Application Review Skill for PR07

## Applicability Rules

### Confirmed Conditions
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - *Evidence*: R01, R03, R05, R06, R12, R15, R18, R19, R20  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - *Evidence*: R02, R03, R05, R07, R08, R09, R12, R14, R17, R18, R19  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"` or `data_access == "anonymous"`  
   - *Evidence*: R02, R03, R05, R09, R12, R15, R18, R19  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - *Evidence*: R03, R05, R07, R08, R12, R15, R18, R19  

---

### Unresolved Conditions
1. **Check A (Entity identity)**  
   - **Observation**: Applied in R01, R02, R03, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Unresolved**: No attribute dependency confirmed (e.g., `supplier_name`, `credential_name`, `supplier_tier`). May be **always required** or tied to unobserved attributes.  

2. **Check B (Account ownership)**  
   - **Observation**: Applied in R01, R02, R03, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20.  
   - **Unresolved**: No attribute dependency confirmed (e.g., `applicant_entity_id`, `account_owner_entity_id`). May be **always required** or tied to unobserved attributes.  

3. **Check C/D**:  
   - **Untested**: Whether Check C applies to `settlement_channel == "platform"` or Check D applies to `settlement_channel == "direct"` (no evidence).  

4. **Check E**:  
   - **Untested**: Whether Check E applies to `data_access == "none"` (no evidence).  

5. **Check F**:  
   - **Untested**: Whether Check F applies to `onsite_service == false` (no evidence).  

---

## Procedure for Applying Rules

### Step 1: Identify Application Attributes
Extract the following attributes from the application:  
- `settlement_region`  
- `settlement_channel`  
- `data_access`  
- `onsite_service`  
- `supplier_tier`  

---

### Step 2: Determine Applicable Checks
Use the confirmed conditions to decide which checks to inspect:  

| Check ID | Condition | Action |
|----------|-----------|--------|
| **C** | `settlement_channel == "direct"` | **Inspect** |
| **D** | `settlement_channel == "platform"` | **Inspect** |
| **E** | `data_access == "personal"` or `"anonymous"` | **Inspect** |
| **F** | `onsite_service == true` | **Inspect** |
| **A/B** | Always inspect (tentative) | **Inspect** (no attribute dependency confirmed) |

---

### Step 3: Inspect and Collect Findings
For each applicable check:  
- Use `inspect(application_id, check_id)`  
- Record:  
  - `finding` (e.g., "consistent", "defective")  
  - `evidence_id` (from the tool response)  

---

### Step 4: Submit Report
- **Include only applicable checks** with their findings and evidence IDs.  
- **Decision Rule**:  
  - `approve` if **all applicable checks** have **non-defective findings** (e.g., "consistent").  
  - `request_changes` if **any applicable check** has a **defective finding** (e.g., "invalid document", "terms missing").  

---

## Unresolved Cases

1. **Check A and B**:  
   - **No attribute dependency** confirmed (e.g., `supplier_name`, `account_owner_entity_id`).  
   - **Possibility**: Always required, but this cannot be confirmed with current data.  

2. **Check C/D**:  
   - **Untested**: Whether Check C applies to `settlement_channel == "platform"` or Check D applies to `settlement_channel == "direct"` (no evidence).  

3. **Check E**:  
   - **Untested**: Whether Check E applies to `data_access == "none"` (no evidence).  

4. **Check F**:  
   - **Untested**: Whether Check F applies to `onsite_service == false` (no evidence).  

---

## Example Report Template

```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "D", "finding": "inapplicable", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "defective", "evidence_id": "V4"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "request_changes"
}
```

---

## Key Constraints

- **No single example establishes a rule** (e.g., Check A/B applicability).  
- **Defective material** (e.g., invalid documents) may still earn a reward (`1`) if the check applies.  
- **Final decision** is `approve` **only if all applicable checks** are **non-defective**.  

**Citations**: All 20 source skills (R01–R20) confirm conditions for checks C, D, E, F. Checks A and B are always inspected due to unresolved dependencies.