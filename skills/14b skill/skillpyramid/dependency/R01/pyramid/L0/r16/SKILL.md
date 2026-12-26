---
name: dependency-r01-r16
description: |
  Provisional Skill: Dictionary Attachment Precedence for Mapping
---

### Provisional Skill: Dictionary Attachment Precedence for Mapping

**Supported Rule**:  
To apply `map_lines` successfully, the `load_dictionary` operation must be completed first. This is inferred from the failure in trajectory **R16**, where the `map_lines` call resulted in a `candidate_void` despite having `source_rows` available. The absence of `dictionary_attached` in the available outputs at that step suggests the dictionary was never loaded, which may be a prerequisite for mapping.

**Applicability**:  
This rule applies when `map_lines` is used in workflows requiring account-to-line assignments. The evidence from R16 rules out executing `map_lines` without prior dictionary attachment. However, the dependency on `load_dictionary` is not explicitly stated in the tool descriptions, leaving room for alternative explanations (e.g., missing `account_index` or unexpanded groups).

**Unresolved Cases**:  
- Whether `load_dictionary` is a formal prerequisite for `map_lines` (not confirmed by tool descriptions).  
- If other expansions (e.g., `expand_period`/`expand_store`) indirectly enable mapping via implicit dependencies.  

**Observations**:  
- In R16, `load_dictionary` was never called, and `dictionary_attached` was absent when `map_lines` failed.  
- The `map_lines` tool’s description does not explicitly require `dictionary_attached`, but its failure coincided with its absence.  

**Actionable Insight**:  
Prioritize `load_dictionary` before `map_lines` in workflows involving account-line mapping, unless tool dependencies explicitly confirm independence.
