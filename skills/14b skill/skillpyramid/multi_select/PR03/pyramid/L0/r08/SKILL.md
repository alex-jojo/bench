---
name: multi-select-pr03-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**  
Each check applies based on the following conditions derived from the observed trajectory **R08**:

| **Check** | **Applicability Condition** | **Observations** | **Evidence** |
|----------|-----------------------------|------------------|--------------|
| **A: Entity identity** | Always required (no attributes specified) | Applied in this case (supplier name matched credential). | No attributes linked; always required. |
| **B: Account ownership** | Required if `data_access` is **not** `none` (i.e., `anonymous` or `personal`) | Applied here (`data_access: anonymous`). | `data_access` determines applicability. |
| **C: Direct settlement documents** | Required if `settlement_channel` is `direct` | Applied here (`settlement_channel: direct`). | `settlement_channel` determines applicability. |
| **D: Platform payment authorization** | **Untested** (not inspected in this case) | Not applicable here (`settlement_channel: direct`). | Evidence rules out applicability when `settlement_channel` is `direct`. |
| **E: Data processing terms** | Required if `data_access` is **not** `none` (i.e., `anonymous` or `personal`) | Applied here (`data_access: anonymous`). | `data_access` determines applicability. |
| **F: Onsite staff credentials** | Required if `onsite_service` is `true` | Applied here (`onsite_service: true`). | `onsite_service` determines applicability. |

---

#### **Key Inferences**  
1. **Check D** is **not required** when `settlement_channel` is `direct` (as in this case). It may be required for `platform` settlements, but this remains untested.  
2. **Check B** and **E** both depend on `data_access` being non-`none`. This suggests a shared dependency on data access scope.  
3. **Check A** and **F** are tied to entity identity and service delivery mode, respectively, with no observed attribute dependencies.  

---

#### **Procedure for Application**  
1. **Inspect checks** based on the above rules:  
   - Always inspect **A**.  
   - Inspect **B** and **E** if `data_access` is `anonymous` or `personal`.  
   - Inspect **C** if `settlement_channel` is `direct`.  
   - Inspect **D** if `settlement_channel` is `platform` (untested in this case).  
   - Inspect **F** if `onsite_service` is `true`.  
2. **Submit a report** with findings and evidence IDs for all applicable checks.  
3. **Decision**:  
   - **Approve** if all applicable checks are `consistent`.  
   - **Request changes** if any applicable check is `defective`.  

---

#### **Unresolved Cases**  
- **Check D** remains untested (no evidence for `platform` settlements).  
- **Check B** and **E** share a dependency on `data_access` but may have distinct logic (e.g., B relates to account ownership, E to data terms). Further data is needed to confirm.  

**Cite**: Trajectory R08, steps 1–5 (all checks A, B, C, E, F applied with reward=1).
