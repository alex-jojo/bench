

# Supplier Application Review Skill (Instance PR11)

## **Applicability Rules**  
Each check is evaluated based on public attributes. Confirmed rules are highlighted; unresolved cases are noted.

---

### **Confirmed Applicability Conditions**
| **Check ID** | **Applicable When** | **Evidence** |
|--------------|----------------------|--------------|
| **C** (Direct settlement documents) | `settlement_channel == "direct"` | R02, R03, R06, R07, R08, R10, R11, R12, R14, R19, R20 |
| **D** (Platform payment authorization) | `settlement_channel == "platform"` | R02, R04, R07, R08, R09, R10, R14, R19 |
| **E** (Data processing terms) | `data_access != "none"` (i.e., `anonymous` or `personal`) | R01, R02, R03, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R19, R20 |
| **F** (Onsite staff credentials) | `onsite_service == true` | R02, R03, R04, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20 |

---

### **Unresolved Applicability**
| **Check ID** | **Observations** | **Uncertainty** |
|--------------|------------------|------------------|
| **A** (Entity identity) | Applied in R01–R08, R13–R20, but no clear attribute dependency (e.g., `data_access`, `supplier_tier`). | Always required? Or tied to `supplier_tier == "premium"` (R14, R19)? No conclusive evidence. |
| **B** (Account ownership) | Applied in R02–R04, R07–R08, R14–R19, but conditions unclear. | Possibly required for `supplier_tier == "premium"` (R14, R19), but also applied when `data_access == "anonymous"` (R02). No definitive rule. |

---

## **Procedure for Applying Rules**

### **Step 1: Extract Public Attributes**
From the application, extract:
- `settlement_region`
- `settlement_channel`
- `data_access`
- `onsite_service`
- `supplier_tier`

### **Step 2: Determine Applicable Checks**
Use the confirmed rules:
- **Check C**: If `settlement_channel == "direct"`, inspect.
- **Check D**: If `settlement_channel == "platform"`, inspect.
- **Check E**: If `data_access != "none"`, inspect.
- **Check F**: If `onsite_service == true`, inspect.

**For unresolved checks (A, B):**
- **Check A**: Inspect unconditionally (tentative rule, pending validation).
- **Check B**: Inspect unconditionally (tentative rule, pending validation).

### **Step 3: Inspect Checks**
Use the `inspect` tool for each applicable check:
```python
inspect(application_id, check_id)
```
- Record `finding` and `evidence_id` from the response.

### **Step 4: Submit Report**
Use `submit_report` with:
```json
{
  "checks": [
    {"check_id": "C", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "E", "finding": "inconsistent", "evidence_id": "V2"}
  ],
  "decision": "request_changes"
}
```
- **Decision**:
  - `approve` if all applicable checks have `finding == "consistent"`.
  - `request_changes` if any applicable check has a defective finding (e.g., `inconsistent`, `invalid`).

---

## **Unresolved Cases**
1. **Check A (Entity identity)**:
   - No attribute dependency confirmed. Could be universally required or tied to `supplier_tier == "premium"` (R14, R19). Further data needed.

2. **Check B (Account ownership)**:
   - Applied in R02–R04, R07–R08, R14–R19, but conditions unclear. May depend on `supplier_tier` or `data_access`. No conclusive rule.

3. **Check C/D**:
   - **C** is confirmed for `settlement_channel == "direct"`, but no evidence for `settlement_region` (e.g., domestic vs. overseas).
   - **D** is confirmed for `settlement_channel == "platform"`, but no evidence for `supplier_tier` influence.

---

## **Key Citations**
- **Check C/D/E/F**: Confirmed in R02, R03, R06–R08, R10–R12, R14–R20.
- **Check A/B**: Tentative in R01–R08, R13–R20, but no definitive rule.

---

**Note**: This skill is provisional. Rules for **Check A** and **Check B** require validation with additional trajectories. Always verify attribute conditions before inspecting checks.