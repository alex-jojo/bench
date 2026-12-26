---
name: multi-select-pr01-r05
description: |
  Provisional Skill for Supplier Review Policy (Instance PR01_multi_v1)
---

### Provisional Skill for Supplier Review Policy (Instance PR01_multi_v1)

#### **Applicability Rules Derived from Trajectory R05**
1. **Check B (Account ownership)**  
   - **Observations**: Applied in this case where `data_access` was **personal**.  
   - **Evidence**: First successful inspection returned `reward=1` (applicable).  
   - **Rule Provisional**: Likely required when `data_access` is **personal**.  
   - **Unresolved**: No data on whether it applies when `data_access` is `anonymous` or `none`.

2. **Check E (Data processing terms)**  
   - **Observations**: Applied in this case where `data_access` was **personal**.  
   - **Evidence**: First successful inspection returned `reward=1` (applicable).  
   - **Rule Provisional**: Likely required when `data_access` is **personal**.  
   - **Unresolved**: No data on whether it applies when `data_access` is `anonymous` or `none`.

3. **Check A (Entity identity)**  
   - **Observations**: Applied in this case.  
   - **Evidence**: First successful inspection returned `reward=1` (applicable).  
   - **Rule Provisional**: No attributes directly tied to this check in the provided data. May be **always required** or dependent on other unobserved attributes.  
   - **Unresolved**: No evidence to distinguish conditions; requires further testing.

4. **Checks C, D, F**  
   - **Observations**: Not inspected in this trajectory.  
   - **Unresolved**: No data to determine applicability rules.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks B and E** if `data_access` is **personal**.  
   - Use `inspect(application_id, "B")` and `inspect(application_id, "E")`.  
2. **Inspect check A** unconditionally (based on limited data).  
3. **Skip checks C, D, F** unless new evidence emerges.  
4. **Submit Report**:  
   - Include findings from applicable checks.  
   - If any check has a **defective finding** (e.g., `account_owner_mismatch`), set `decision="request_changes"`.  
   - Example from R05:  
     ```json
     {
       "checks": [
         {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V1"},
         {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
         {"check_id": "E", "finding": "consistent", "evidence_id": "V3"}
       ],
       "decision": "request_changes"
     }
     ```

---

#### **Key Constraints**
- **No assumptions** about checks not tested in this trajectory (C, D, F).  
- **Avoid overgeneralization**: A single example (R05) cannot confirm "always" or "never" rules.  
- **Preserve alternatives**: For example, check A might depend on `supplier_tier` or other attributes not observed here.  

**Cited Trajectory**: R05 (steps 1–4).  
**Remaining Uncertainties**: Rules for checks C, D, F; conditions for check A beyond `data_access`.
