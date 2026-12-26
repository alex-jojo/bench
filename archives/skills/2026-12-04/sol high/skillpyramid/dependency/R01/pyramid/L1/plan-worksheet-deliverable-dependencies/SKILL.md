---
name: plan-worksheet-deliverable-dependencies
description: |
  Work backward from a worksheet deliverable to compose the fewest legal processing calls, preserve the requested output, and verify publication.
---

# Plan Worksheet Deliverable Dependencies

## Purpose
Turn a worksheet work order into a minimal legal plan. Choose lower-level skills by the requested output and current worksheet state, not by tool-list order or a fixed processing sequence.

## When to Use
Use when a supplier worksheet may already contain some required outputs, processing is single-use, and the order can request a group key, an index or dictionary, original postings, mapped detail, or grouped totals.

## Inputs / Expected Context
- The exact `required_output`, including any required row detail or grouping keys.
- `starting_stock`, subsequent receipts and their `available_outputs`, and any known group nesting.
- The remaining calls and work units, and evidence for the prerequisites of any proposed action. `episode_completed_operations` does not include supplier work.

## Workflow
1. **Set the stopping condition.** Identify what must still be present at publication. If the supplied worksheet already meets the request, publish without processing.
2. **Work backward from what is missing.** Identify the producer of each missing required output, then trace only its established prerequisites. Reuse supplied and completed outputs. If expansion is needed, open only the exposed outermost remaining group and stop expanding at the depth the request requires. Independent operations may be reordered only when their prerequisites are satisfied.
3. **Select the matching lower-level route.** Use the following references as branches, not as a checklist. Match both the deliverable and the starting state; a verified route for one state is not proof for another.

   **Group-key handoffs**
   - [reuse skill: dependency-r01-r01 | when: the handoff stops at the period key | provides: the minimal period-key route]
   - [reuse skill: dependency-r01-r02 | when: the store handoff matches the verified period-then-store layout | provides: expansion to the store key only]
   - [reuse skill: dependency-r01-r03 | when: the account handoff matches the verified three-layer layout | provides: expansion to the account key in worksheet order]

   **Index and dictionary handoffs**
   - [reuse skill: dependency-r01-r09 | when: an index is requested with period and store expansions supplied | provides: the inferred index-only route without account expansion]
   - [reuse skill: dependency-r01-r04 | when: a dictionary is requested and the index is supplied | provides: the verified dictionary-only handoff without new expansions]
   - [reuse skill: dependency-r01-r12 | when: a dictionary is requested without an index and only period is open | provides: evidence that further expansion alone did not make loading legal]
   - [reuse skill: dependency-r01-r19 | when: a dictionary is requested without an index and period and store are open | provides: the inferred index-and-dictionary route and its evidence limits]

   **Posting detail and totals**
   - [reuse skill: dependency-r01-r08 | when: original postings are requested and matching groups remain closed | provides: the verified route to source rows without transformation]
   - [reuse skill: dependency-r01-r05 | when: mapped detail is requested and period, store, and index are supplied | provides: the verified route from the remaining account group to mapped detail]
   - [reuse skill: dependency-r01-r06 | when: mapped detail is requested and source rows are present but index and dictionary are missing | provides: the verified preparation and mapping route without re-expansion]
   - [reuse skill: dependency-r01-r10 | when: mapped detail is requested with period and index supplied but store and account still closed | provides: the verified route through the remaining groups to mapped detail]
   - [reuse skill: dependency-r01-r07 | when: signed totals by period, store, and reporting line are requested with source rows and index supplied | provides: the verified composition of dictionary loading, mapping, and aggregation]

4. **Apply the relevant state checks before processing or publishing.** Use receipts to update both current availability and which operations have already run. Inspect only if it can resolve a material uncertainty the work order and receipts do not settle; it costs a call even though it uses no work units.
   - [reuse skill: dependency-r01-r11 | when: the store group is not established as exposed | provides: the check against substituting indexing or dictionary loading for an outer expansion]
   - [reuse skill: dependency-r01-r13 | when: period is open but account is not established as exposed | provides: the check against skipping a possible intervening group]
   - [reuse skill: dependency-r01-r14 | when: an index is supplied but the order's operation history is empty | provides: the duplicate-processing check for supplier outputs]
   - [reuse skill: dependency-r01-r15 | when: mapping is proposed with index and dictionary present but no source rows | provides: evidence that this state is insufficient for mapping]
   - [reuse skill: dependency-r01-r16 | when: mapping is proposed with source rows and index present but no dictionary | provides: evidence that this state is insufficient for mapping]
   - [reuse skill: dependency-r01-r17 | when: aggregation is proposed before mapped rows exist or mapped detail is the target | provides: the check against premature or unnecessary aggregation]
   - [reuse skill: dependency-r01-r18 | when: publication is proposed for an account handoff with only period and store open | provides: the check that intermediate expansions do not satisfy the handoff]
   - [reuse skill: dependency-r01-r20 | when: source rows are available for an original-posting request | provides: the stopping rule that prevents replacing postings with mapped rows or totals]

5. **Publish at the target state.** Mapping replaces `source_rows` with `mapped_rows`; aggregation replaces `mapped_rows` with `store_totals`. Do not perform a downstream transformation that removes the requested output. Publish once the current worksheet meets the full request.

## Verification
After each processing call, check the receipt for completion and confirm `available_outputs` reflects additions and replacements. A completed operation, with or without reward, is not proof that the deliverable is ready. Before publishing, verify the requested output and its required detail or grouping. After publishing, confirm `terminal.task_success: true`.

## Constraints / Guardrails
- Repeating supplier or completed processing, or calling a producer with a missing prerequisite, permanently voids the candidate. Never use a processing call to test a guess.
- Do not infer a universal group order or prerequisite from one successful route. An output present during a successful call may have been incidental; a failed call may not identify the missing condition. A reported call minimum can support an inferred route but does not verify an untried sequence.
- Every attempted action costs a call. Applied processing costs one work unit, and processing with no work units left cannot advance the worksheet. Inspection and publication use no work units. Publication ends the order, so do not use it to test an incomplete deliverable.

## Output
An accepted worksheet at the requested output level, produced with the fewest legal calls supported by the known state.
