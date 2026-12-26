---
name: dependency-r01-r04
description: |
  Provisional Skill: Dictionary Attachment Workflow
---

### Provisional Skill: Dictionary Attachment Workflow

**Supported Rule:**  
To satisfy a work order requiring the `dictionary_attached` output, the `load_dictionary` tool must be executed **before** publication. This is confirmed by trajectory **R04**, where `load_dictionary` (step 2) produced `dictionary_attached`, enabling successful publication (step 4). The intermediate inspection (step 3) validated the availability of `dictionary_attached` post-load.

**Applicability:**  
This rule applies when the target deliverable explicitly requires the account dictionary to be attached, and the starting_stock does not already include `dictionary_attached`. The trajectory demonstrates that no prior expansions (e.g., `expand_account`, `expand_store`) or processing steps (e.g., `index_accounts`, `map_lines`) are required for this specific task.

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** Tools like `index_accounts` (produces `account_index`) or expansions (`expand_account`, etc.) do not attach dictionaries. The trajectory confirms these are irrelevant here.  
- **Untested:** Whether alternative dictionary sources (e.g., external files) could bypass `load_dictionary` is not addressed. However, the public interface specifies `load_dictionary` as the only method for attaching dictionaries, per its tool description.

**Unresolved Cases:**  
A single trajectory cannot confirm if `load_dictionary` is universally required for all dictionary-related tasks. For example, if a work order required a different dictionary type (not specified here), alternative workflows might exist. However, within the given context, `load_dictionary` is the only valid method.
