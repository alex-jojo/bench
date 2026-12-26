---
name: dependency-r05-r04
description: |
  Provisional Skill: Dictionary Attachment Workflow
---

### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule**:  
When the required output is `dictionary_attached` and the worksheet already contains `account_index` (as in starting_stock), applying `load_dictionary` directly fulfills the deliverable. This is evidenced by trajectory **R04**, where `load_dictionary` produced `dictionary_attached` in 1 call, enabling successful publication.

**Applicability**:  
This rule applies to tasks where the target is to attach an account dictionary and the `account_index` is preloaded. The trajectory confirms that no prior expansions (e.g., `expand_account`, `expand_store`) or mappings (`map_lines`) were needed for this specific handoff.

**Unresolved Cases**:  
- **Untested Possibilities**: Other workflows (e.g., using `index_accounts` first or expanding groups) might also achieve `dictionary_attached` in different contexts. These remain untested here.  
- **Ruled Out**: The evidence excludes the need for `map_lines` or `aggregate` in this task, as their outputs (`mapped_rows`, `store_totals`) were not required for publication.  

**Alternative Explanations**:  
A single example cannot confirm `load_dictionary` is universally required for dictionary attachment. Other tasks might necessitate additional steps (e.g., expanding groups first). However, in this instance, **R04** establishes `load_dictionary` as a valid, minimal-path solution when prerequisites are met.  

**Cited Trajectory**: R04 (steps 2–4).
