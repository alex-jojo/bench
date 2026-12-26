---
name: dependency-r10-r11
description: |
  Provisional Skill: Period Expansion Prerequisites with Prerequisite Validation
---

### Provisional Skill: Period Expansion Prerequisites with Prerequisite Validation

**Supported Rule:**  
Expanding a period group (`expand_period`) requires completing prior operations that provide necessary data dependencies. This skill now delegates prerequisite validation to the [reuse skill: inspect-and-validate-prerequisites | when: target operation prerequisites | provides: validation check for dependencies] atomic skill to ensure `expand_period` is only executed when dependencies like `mapped_rows` or `store_expanded` are available.

**Applicability:**  
- **Confirmed:** The trajectory establishes that `expand_period` cannot be applied when prerequisite data (e.g., mapped records or aggregated totals) is missing.  
- **Untested:** It is unclear whether `expand_period` would succeed if executed after `map_lines` or `aggregate`, as those steps were not attempted in this case.  

**Unresolved Cases:**  
- Whether `expand_period` depends on `mapped_rows` or `store_totals` specifically.  
- If alternative orders (e.g., `map_lines` → `expand_period`) could avoid voiding the candidate.  

**Observations from R11:**  
- After `load_dictionary` (producing `dictionary_attached`) and `index_accounts` (producing `account_index`), `expand_period` failed with `candidate_void`.  
- No `mapped_rows` or `store_expanded` were present, indicating missing prerequisites for period expansion.  

**Alternative Explanations:**  
- The failure might also stem from insufficient work units or incorrect grouping keys for aggregation, though these were not explicitly tested.

**Workflow:**  
1. [reuse skill: inspect-and-validate-prerequisites | when: target operation prerequisites | provides: validation check for dependencies]  
2. If prerequisites (e.g., `mapped_rows`, `store_expanded`) are confirmed, execute `expand_period`.  
3. If prerequisites are unmet, skip `expand_period` to avoid voiding the candidate.  

**Verification:**  
- Confirm that the [reuse skill: inspect-and-validate-prerequisites | when: target operation prerequisites | provides: validation check for dependencies] is invoked before `expand_period`.  
- Ensure `expand_period` is skipped if prerequisites like `mapped_rows` or `store_expanded` are missing.  

**Constraints / Guardrails:**  
- Use the delegated validation skill to avoid redundant prerequisite checks.  
- Operations with unmet prerequisites must be skipped to prevent voiding the candidate.  

**Output:**  
A worksheet state where `expand_period` is only executed when its prerequisites (e.g., `mapped_rows`, `store_expanded`) are confirmed via [reuse skill: inspect-and-validate-prerequisites | when: target operation prerequisites | provides: validation check for dependencies], preventing irreversible failures.
