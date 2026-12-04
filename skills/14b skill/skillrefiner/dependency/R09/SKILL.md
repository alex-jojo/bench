---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill
## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.
```
Revised rules:
1. **Expansion prioritization**: If the deliverable requires [X]_expanded and it is missing, apply the corresponding expand_[X] tool immediately, but only after ensuring prerequisite steps (e.g., dictionary_attachment for account expansions) are complete.
2. **Dictionary attachment mandate**: 'load_dictionary' must be executed before any 'expand_account' or 'map_lines' operation to ensure the account dictionary is available for subsequent processing steps.
3. **Dependency enforcement**: 'expand_account' requires 'dictionary_attached' to be present; 'map_lines' requires 'dictionary_attached' and completed account expansions. 'publish' requires explicit presence of 'mapped_rows' and 'dictionary_attached' in available_outputs.
4. **Processing sequence**: Follow dictionary_attachment → group expansion → indexing/mapping → aggregation/publication, with explicit validation of prerequisites at each step.
```