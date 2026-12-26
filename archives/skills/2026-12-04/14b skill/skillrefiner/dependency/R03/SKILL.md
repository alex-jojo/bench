---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill
## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.
```
**Key Rules:**
1. **Inspect First:** Always begin with `inspect` to identify available outputs, required dependencies, and remaining resources before applying any processing operation.
2. **Prerequisite Validation:** Before applying any operation, explicitly verify that all required inputs are present in `available_outputs`. Specifically:
   - `map_lines` requires both `account_index` and `source_rows`
   - `aggregate` requires `mapped_rows`
   - `expand_account`/`expand_store`/`expand_period` require no prerequisites but must be applied before their outputs can be used
3. **Minimal Sequence:** Apply only the minimal sequence of operations needed to produce the target deliverable, reusing existing outputs when possible.
4. **Expansion Priority:** 
   - Use `expand_period` first if `period_expanded` or `source_rows` are needed
   - Use `expand_store`/`expand_account` only when their specific outputs are required for the deliverable
5. **Direct Publication:** Publish immediately when the worksheet meets the deliverable requirements, without unnecessary post-processing steps.
```
