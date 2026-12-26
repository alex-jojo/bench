---
name: dependency-r02-r14
description: |
  Provisional Skill: **Avoid applying `load_dictionary` before completing necessary expansions**
---

### Provisional Skill: **Avoid applying `load_dictionary` before completing necessary expansions**

#### Observations:
- In trajectory **R14**, the `load_dictionary` operation was applied when the available outputs were `[base_worksheet, dictionary_attached, period_expanded]`. This caused an irreversible failure (`candidate_void`) and ended the work order.
- The `dictionary_attached` was already present in `starting_stock`, suggesting the dictionary was already loaded. Applying `load_dictionary` again may have been redundant or premature.
- The failure occurred despite `dictionary_attached` being available, indicating that **prerequisites for `load_dictionary` might not have been fully met** (e.g., missing expansions like `account_expanded` or `store_expanded`).

#### Applicability:
- **Untested possibility**: The `load_dictionary` might require prior expansions (e.g., `expand_account`) to resolve dependencies before attaching the dictionary.
- **Evidence rules out**: Applying `load_dictionary` when `dictionary_attached` is already present in `starting_stock` is unnecessary and risks failure if prerequisites (e.g., expansions) are unmet.

#### Unresolved Cases:
- Whether `load_dictionary` depends on specific expansions (e.g., `expand_account`) is untested in this trajectory.
- The exact prerequisites for `load_dictionary` are not explicitly documented in the public interface.

#### Alternative Explanations:
- The `dictionary_attached` in `starting_stock` might be invalid or incomplete, but this is not confirmed by the evidence.
