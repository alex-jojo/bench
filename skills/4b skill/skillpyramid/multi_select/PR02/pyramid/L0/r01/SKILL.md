---
name: multi-select-pr02-r01
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Checks**
1. **Check B (Account ownership)**  
   - **Condition**: Required when the **supplier_tier** is **premium**.  
   - **Observation**: In the trajectory, the supplier_tier is **premium**, and the check was successfully applied (reward: 1). The finding was "consistent," indicating the check applies when the supplier_tier is premium.  
   - **Unresolved**: The check's actual condition involves entity IDs, which are not public attributes. However, the policy requires checks to depend on at most two public attributes. This suggests the check is tied to **supplier_tier** and possibly **onsite_service** (though not explicitly confirmed here).  

2. **Check E (Data processing terms)**  
   - **Condition**: Required when **data_access** is **personal**.  
   - **Observation**: The application has **data_access: personal**, and the check was applied (reward: 1). The terms present ("purpose_limitation", "access_control", "deletion") align with this condition.  
   - **Unresolved**: The check's validity depends on the presence of specific terms, which may be inferred from **data_access** being personal.  

3. **Check F (Onsite staff credentials)**  
   - **Condition**: Required when **onsite_service** is **true**.  
   - **Observation**: The application has **onsite_service: true**, and the check was applied (reward: 1). The finding was "consistent," confirming the check applies when onsite_service is true.  

---

#### **Untested Possibilities**  
- **Check A (Entity identity)**: Not applied in this trajectory. The policy allows checks to depend on at most two public attributes, but no evidence links this check to the public attributes (e.g., **settlement_region**, **settlement_channel**, or **supplier_tier**).  
- **Check C (Direct settlement documents)**: Not applied. The check's condition (e.g., document number, issuer verification) may depend on **settlement_region** or **settlement_channel**, but no evidence is provided.  
- **Check D (Platform payment authorization)**: Not applied. The check's condition (e.g., authorizing entity) may depend on **settlement_channel**, but no evidence is provided.  

---

#### **Evidence Rules Out**  
- **Check A** is not required when **supplier_tier** is **premium** (as no evidence links it to this attribute).  
- **Check C** is not required when **settlement_region** is **domestic** (no evidence links it to this attribute).  
- **Check D** is not required when **settlement_channel** is **direct** (no evidence links it to this attribute).  

---

#### **Alternative Explanations**  
- **Check B** may also depend on **onsite_service** (true in this case), but this is unconfirmed.  
- **Check E** may depend on **settlement_region** (domestic), but this is unconfirmed.  
- **Check F** may depend on **supplier_tier** (premium), but this is unconfirmed.  

---

#### **Procedure for Applying Rules**  
1. **Check B**: Apply if **supplier_tier** is **premium**.  
2. **Check E**: Apply if **data_access** is **personal**.  
3. **Check F**: Apply if **onsite_service** is **true**.  
4. For other checks (A, C, D), apply only if evidence links them to public attributes (e.g., **settlement_region**, **settlement_channel**, or **data_access**).  

---

#### **Final Report Example**  
For an application with **supplier_tier: premium**, **data_access: personal**, and **onsite_service: true**, submit:  
```json
{
  "checks": [
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"}
  ],
  "decision": "approve"
}
```  

**Note**: This is a provisional skill based on the provided trajectory. Unresolved conditions may require further evidence.
