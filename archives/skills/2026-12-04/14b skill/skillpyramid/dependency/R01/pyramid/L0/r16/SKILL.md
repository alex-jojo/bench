---
name: dependency-r01-r16
description: |
  Provisional Skill: Dictionary Attachment Prerequisite for Mapping
---

### Provisional Skill: Dictionary Attachment Prerequisite for Mapping

**Supported Rule**:  
The `load_dictionary` tool must be executed **before** `map_lines` to avoid voiding the candidate. Observations from trajectory **R16** show that attempting `map_lines` without first attaching the account dictionary (via `load_dictionary`) resulted in irreversible failure (`candidate_void`). This establishes that the dictionary is a prerequisite for mapping lines.

**Applicability**:  
This rule applies when the worksheet lacks the `dictionary_attached` output. The failure in R16 occurred after `index_accounts` (which produced `account_index`) but before `load_dictionary`, confirming that the dictionary is required for `map_lines` to succeed.

**Untested Possibilities**:  
- Whether `map_lines` could succeed if the dictionary was attached **after** mapping (though this is unlikely given the irreversible failure).  
- Whether alternative tools (e.g., `expand_account` or `index_accounts`) could implicitly provide dictionary data without `load_dictionary`.  

**Evidence-Ruled-Out Cases**:  
- The possibility of executing `map_lines` without `dictionary_attached` is invalidated by the failure in R16.  
- The assumption that `account_index` alone suffices for mapping is disproven by the same failure.  

**Alternative Explanations**:  
While the failure could theoretically stem from missing `source_rows` or insufficient work units, the trajectory confirms `source_rows` were present and work units were available (6 remaining after step 2). Thus, the dictionary dependency is the most plausible cause.  

**Trajectory Reference**:  
- **R16**: `map_lines` failed after `index_accounts` but before `load_dictionary`, with `dictionary_attached` absent.
