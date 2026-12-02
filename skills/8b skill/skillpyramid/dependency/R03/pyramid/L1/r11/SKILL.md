---
name: dependency-r03-r11
description: |
  Ensure account expansion prerequisites are met before invoking expand-account
---

### Provisional Skill: Account Expansion Prerequisites

**Supported Rule:**  
[reuse skill: expand-account | when: account_expanded required | provides: account group expansion]  
This skill ensures `account_expanded` is only invoked when `mapped_rows` or `source_rows` exist, preventing candidate voids as observed in trajectory R11.

**Applicability:**  
Use this rule when the target deliverable includes `account_expanded`, and the worksheet lacks `mapped_rows` or `source_rows` at the time of invoking `expand-account`.

**Unresolved Cases:**  
- The failure in R11 could stem from an untested possibility that `expand-account` depends on an unlisted prerequisite (e.g., a specific aggregation state).  
- The order of operations (e.g., `map_lines` before `expand-account`) remains unconfirmed, as the trajectory did not include `map_lines`.

**Observations:**  
- Trajectory R11 failed at `expand-account` (step 4) with a candidate void, despite prior steps completing `load_dictionary`, `index_accounts`, and `inspect`.  
- The absence of `mapped_rows` or `source_rows` in the available outputs (`["base_worksheet", "dictionary_attached", "account_index"]`) suggests these were missing prerequisites.

**Alternative Explanations:**  
- The `expand-account` tool might require an unmentioned dependency (e.g., a specific store or period group expansion).  
- The candidate void could result from a system constraint (e.g., duplicate operation attempts) rather than missing data.

**Citation:**  
Trajectory R11 (step 4) demonstrates that `expand-account` fails without `mapped_rows` or `source_rows`, ruling out its execution in the absence of these outputs.
