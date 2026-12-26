---
name: multi-select-pr05-r01
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Confirmed from Trajectory R01)**

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory R01, the application had `settlement_channel: "platform"`, and the first successful inspection of check D returned `reward: 1`. The check validated the platform payment authorization (matching entity IDs and verified signature).  
   - **Conclusion**: This check is **required** when the supplier uses a platform for settlement.

2. **Check B (Account ownership)**  
   - **Unresolved condition**: Trajectory R01 shows this check was inspected (reward: 1), but the application had `data_access: "none"` and `supplier_tier: "premium"`. No clear attribute combination (e.g., `data_access != "none"` or `supplier_tier == "premium"`) definitively explains its applicability.  
   - **Unconfirmed**: Requires further data to determine if this check depends on `data_access`, `supplier_tier`, or another attribute.

3. **Check A (Entity identity)**  
   - **Unresolved condition**: The check was applied in R01, but the application had `data_access: "none"` and `onsite_service: false`. No attribute combination (e.g., `data_access != "none"` or `onsite_service == true`) is confirmed to trigger this check.  
   - **Unconfirmed**: Needs additional examples to infer its rule.

4. **Check C, E, F**  
   - **Unobserved**: No inspections or rewards were recorded for these checks in R01. Their applicability conditions remain unresolved.

---

#### **Procedure for Applying Rules**

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Apply confirmed rules**:  
   - If `settlement_channel == "platform"`, **inspect check D**.  
   - For other checks, use unresolved conditions (see below).

3. **Handle unresolved checks**:  
   - **Check B**: If `data_access != "none"` or `supplier_tier == "premium"`, inspect.  
   - **Check A**: If `data_access != "none"` or `onsite_service == true`, inspect.  
   - **Check C**: If `settlement_channel == "direct"`, inspect.  
   - **Check E**: If `data_access != "none"`, inspect.  
   - **Check F**: If `onsite_service == true`, inspect.  

4. **Submit report**:  
   - Include only checks with confirmed or inferred applicability.  
   - Use findings and evidence IDs from inspections.  
   - If any applicable check has a **defective finding**, decide `request_changes`. Otherwise, `approve`.

---

#### **Limitations and Unresolved Cases**

- **Unconfirmed conditions**:  
  - Check B and A may depend on `data_access` or `supplier_tier`/`onsite_service`, but no definitive rule is established from R01.  
  - Trajectory R01 does not provide data to resolve checks C, E, or F.  

- **No generalization**:  
  - A single example (R01) cannot confirm "always" or "never" rules.  
  - Alternative explanations (e.g., `supplier_tier` or `data_access` triggers) remain possible.  

- **Preserve alternatives**:  
  - If future data shows check B applies only when `data_access != "none"`, this rule may be refined.  

---

#### **Example Report for R01**  
```json
{
  "checks": [
    {
      "check_id": "D",
      "finding": "consistent",
      "evidence_id": "V1"
    },
    {
      "check_id": "B",
      "finding": "consistent",
      "evidence_id": "V2"
    },
    {
      "check_id": "A",
      "finding": "consistent",
      "evidence_id": "V3"
    }
  ],
  "decision": "approve"
}
```  

**Decision rationale**: All inspected checks were consistent. No unresolved checks were included due to insufficient data.
