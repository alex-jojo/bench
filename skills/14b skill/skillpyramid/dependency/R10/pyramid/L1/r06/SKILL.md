---
name: dependency-r10-r06
description: |
  Provisional Skill: **Dictionary-Index-Mapping Workflow with Prerequisite Validation**
---

### Provisional Skill: **Dictionary-Index-Mapping Workflow with Prerequisite Validation**

**Supported Rule**:  
When the deliverable requires `mapped_rows`, the sequence **`inspect-and-validate-prerequisites` → `load_dictionary` → `index_accounts` → `map_lines` → `publish`** is sufficient if the worksheet already contains `source_rows` and expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). This path avoids unnecessary expansions and leverages pre-existing prerequisites through explicit validation.

**Applicability**:  
- Confirmed by trajectory **R06**, where these steps completed the task in 4 calls (optimal).  
- `load_dictionary` and `index_accounts` establish account mappings, enabling `map_lines` to assign reporting lines.  
- Publication succeeded immediately after `map_lines`, indicating no further processing was needed for this deliverable.

**Unresolved Cases**:  
- **Untested Possibilities**: Could `expand_account` or `expand_period` be required if the worksheet lacks pre-expanded groups? (Not tested here.)  
- **Evidence-Ruled-Out**: Trajectory R06 shows that `aggregate` and `expand_store` are unnecessary for this deliverable, as their outputs (`store_totals`, `store_expanded`) were not required.  

**Alternative Explanations Preserved**:  
- Other sequences (e.g., reordering `index_accounts` and `load_dictionary`) might also work.  
- The necessity of pre-existing expanded groups (`account_expanded`, etc.) is not universally tested here.  

**Observation Citations**:  
- Trajectory R06 steps 1–4 confirm the workflow’s validity.  
- Terminal outcome: `task_success` with `correct_submission` and `qualified_call_efficiency` of 1.0.

**Workflow**:  
1. **Inspect the worksheet** to confirm available outputs and remaining resources.  
2. [reuse skill: inspect-and-validate-prerequisites | when: checking for source_rows and expanded groups | provides: validation of prerequisites]  
3. Execute `load_dictionary` to attach the account dictionary.  
4. Execute `index_accounts` to build the batch index linking source accounts to supplier record keys.  
5. Execute `map_lines` to assign a reporting line to each original posting.  
6. Execute `publish` to submit the current worksheet for the requested delivery.  

**Verification**:  
- Confirm that all prerequisites for each operation were explicitly validated before execution using `inspect-and-validate-prerequisites`.  
- Ensure the operation sequence proceeds only when dependencies are fully met.  

**Constraints / Guardrails**:  
- Operations with unmet prerequisites must be skipped to avoid voiding the candidate.  
- Redundant inspections or operations that do not contribute to the deliverable should be avoided.  

**Output**:  
A worksheet state where operations are only executed when their prerequisites are satisfied, preventing irreversible failures and ensuring dependency-compliant processing.
