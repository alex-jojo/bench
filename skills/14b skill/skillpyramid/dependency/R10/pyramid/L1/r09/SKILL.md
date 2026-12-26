---
name: dependency-r10-r09
description: |
  Provisional Skill: Dictionary Attachment Workflow with Prerequisite Validation
---

### Provisional Skill: Dictionary Attachment Workflow with Prerequisite Validation

**Supported Rule:**  
When the target is to attach the account dictionary (`dictionary_attached`), the `load_dictionary` tool must be applied **after** validating that the worksheet state satisfies prerequisites. This includes ensuring `source_rows` and `account_expanded` are available, which may require prior execution of `expand_account`.

**Applicability:**  
- **Established by Observations (Trajectory R09):**  
  - The required output `dictionary_attached` was achieved by calling `load_dictionary` after `expand_account` (which produced `account_expanded` and `source_rows`).  
  - No prior use of `index_accounts` or `map_lines` was needed here, as the deliverable only required dictionary attachment.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether `load_dictionary` could be applied directly without prior `expand_account` (if `source_rows` were already available via starting_stock).  
- **Ruled Out:** The need for `aggregate`, `map_lines`, or `index_accounts` in this specific task, as they were not required to meet the deliverable.  

**Unresolved Cases:**  
- A single example (R09) cannot confirm whether `expand_account` is universally required for `load_dictionary` or if alternative paths (e.g., pre-existing `source_rows`) could bypass it.  
- Alternative explanations (e.g., `expand_account` being a redundant step in this case) remain plausible without further evidence.  

**Preserved Alternatives:**  
- If future tasks show `load_dictionary` can succeed without `expand_account`, this rule would need revision.  
- The dependency on `expand_account` may be specific to the initial worksheet state in R09.

**Workflow:**  
1. [reuse skill: inspect-and-validate-prerequisites | when: before applying load_dictionary | provides: ensure `source_rows` and `account_expanded` are available]  
2. If `source_rows` is not available, execute `expand_account` to generate it.  
3. Apply `load_dictionary` to attach the account dictionary.  

**Verification:**  
- Confirm that `inspect-and-validate-prerequisites` was used to validate `source_rows` and `account_expanded` before attempting `load_dictionary`.  
- Ensure `load_dictionary` is only executed when prerequisites are fully satisfied.
