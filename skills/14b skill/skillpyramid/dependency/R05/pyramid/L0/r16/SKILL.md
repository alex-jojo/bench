---
name: dependency-r05-r16
description: |
  Provisional Skill: **Dictionary Attachment Before Indexing**
---

### Provisional Skill: **Dictionary Attachment Before Indexing**

**Supported Rules:**
- **Observation:** In trajectory R16, the `index_accounts` operation was executed before `load_dictionary`, resulting in a `candidate_void` during `map_lines`. This suggests that `load_dictionary` (attaching the account dictionary) may be a prerequisite for `index_accounts` to produce a valid `account_index` required for subsequent mapping.
- **Applicability:** The failure during `map_lines` (step 4) occurred after `index_accounts` (step 3) was completed, indicating a potential dependency chain: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate`. The absence of `dictionary_attached` in available outputs at step 3 implies the dictionary was not loaded before indexing, which may have invalidated the `account_index` or its use in mapping.
- **Untested Possibility:** The system may allow `index_accounts` without `load_dictionary`, but this case shows it can lead to failure in downstream steps. The evidence does not rule out alternative dependencies (e.g., `index_accounts` might not strictly require `load_dictionary` if the dictionary is implicitly available).

**Unresolved Cases:**
- A single trajectory cannot confirm whether `load_dictionary` is universally required before `index_accounts`. Alternative explanations (e.g., the dictionary was already implicitly attached) remain plausible.
- The exact prerequisites for `map_lines` are unclear. While `source_rows` and `account_index` were present, the failure suggests a missing dependency (e.g., a valid `account_index` requiring `dictionary_attached`).

**Key Takeaway:**  
To avoid voiding the candidate, prioritize attaching the dictionary (`load_dictionary`) before indexing accounts (`index_accounts`). This ensures downstream operations like `map_lines` and `aggregate` have valid prerequisites. However, this rule is provisional and requires further testing to confirm universality.
