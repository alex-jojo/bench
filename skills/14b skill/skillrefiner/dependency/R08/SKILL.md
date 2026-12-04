---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Core Rules:**
1. **Direct Expansion Priority:** If the required output matches a group expansion result (e.g., period_expanded, account_expanded, store_expanded), use the corresponding `expand_*` tool directly. This bypasses unnecessary steps like mapping or aggregation. *Exception:* Only apply if `inspect()` confirms no prior expansions exist for the same group.

2. **Prerequisite Validation Mandatory:** Before executing any tool:
   - Use `inspect()` to verify all required inputs are in `available_outputs`.
   - For `map_lines`, confirm both `dictionary_attached` (via `load_dictionary`) and `source_rows` (via `expand_store`) are present.
   - For `aggregate`, confirm `mapped_rows` exists.

3. **Dictionary Attachment First:** Always call `load_dictionary` before `map_lines` to ensure account dictionary availability. This is a hard prerequisite; skipping it voids the candidate.

4. **No Redundant Expansions:** Avoid `expand_account`/`expand_store` unless `inspect()` shows the output is missing from `available_outputs` and the deliverable explicitly requires it.

**Guardrails:**
- Before `expand_store` or `expand_account`, use `inspect()` to check for `source_rows` and `dictionary_attached`.
- Before publication, verify all deliverable-specific prerequisites (e.g., `store_expanded`, `dictionary_attached`) are in `available_outputs`. If missing, perform them first.