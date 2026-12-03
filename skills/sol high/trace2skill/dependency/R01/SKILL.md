---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


- Before calling any tool, compare `starting_stock` with the full deliverable. Work backward from each missing required output to its producer and verified prerequisites. Reuse supplied and completed outputs; skip unrelated branches. Do not infer a prerequisite from historical call order: if `index_accounts` can already run, do not expand accounts just to build the index.
- Use `starting_stock` for the initial state and the latest `available_outputs` thereafter. Before each processing call, verify that its prerequisites are currently present and that neither the supplier nor you have already run it. Supplier work may be absent from `episode_completed_operations`, and a missing output may have been replaced rather than never produced. Use `inspect` only if unresolved state could change the next action or publication decision. Never reinspect unchanged state or use processing to probe readiness.
- Follow the worksheet's actual nesting. Expand only the exposed outermost group, one group per call. Open only the missing enclosing groups, then open the target group itself if required. In period → store → account nesting, neither `period_expanded` nor `account_index` exposes account while store is still closed; once period and store are open, run `expand_account` if `account_expanded` is still required.
- Preserve the requested row detail. For original postings without reporting lines, expose and keep `source_rows`; do not map or aggregate. For postings with reporting lines, target `mapped_rows`: `map_lines` requires `source_rows`, `account_index`, and `dictionary_attached`, and replaces `source_rows`. If the dictionary is required but missing, `load_dictionary` produces `dictionary_attached` and requires `account_index`; build the index only if it is missing and needed. An attached dictionary needs no reattachment, and the index alone does not substitute for it. Run `aggregate` only for required totals: it requires and replaces `mapped_rows` with `store_totals`.
- Publish as soon as the current worksheet meets every delivery requirement, including when `starting_stock` already suffices. Do not publish based on an output that was present only in an earlier state, and do not add a final inspection when readiness is already known.
