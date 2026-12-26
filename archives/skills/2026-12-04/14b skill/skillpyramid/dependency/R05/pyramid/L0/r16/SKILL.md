---
name: dependency-r05-r16
description: |
  Provisional Skill: Load Dictionary Before Mapping Lines
---

### Provisional Skill: Load Dictionary Before Mapping Lines

**Observations:**
- In trajectory **R16**, the steps `expand_store` and `index_accounts` were successfully applied, producing `source_rows` and `account_index`.
- The attempt to execute `map_lines` resulted in **candidate_void** and terminated the order. This suggests that `map_lines` had a missing prerequisite, likely related to the absence of `dictionary_attached` (which is produced by `load_dictionary`).

**Established Rules:**
- `map_lines` requires the account dictionary to be attached (`dictionary_attached`) to function correctly. The failure to load the dictionary before mapping lines caused the void.
- `expand_store` and `index_accounts` are valid early steps when `source_rows` and `account_index` are needed but not yet present.

**Untested Possibility:**
- Whether `map_lines` could succeed if `load_dictionary` were executed **before** `map_lines` (instead of being omitted entirely). This remains untested in the trajectory.

**Unresolved Cases:**
- The exact dependency between `load_dictionary` and `map_lines` is not explicitly documented in the tool descriptions. While the evidence implies a dependency, it is not definitively confirmed by the provided interface.

**Applicability:**
- For future tasks requiring `map_lines`, prioritize loading the dictionary (`load_dictionary`) before attempting to map lines. This aligns with the observed failure in R16 and avoids voiding the candidate.
