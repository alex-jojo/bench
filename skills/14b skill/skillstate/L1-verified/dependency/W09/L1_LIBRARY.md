# L1 Skill Library

## W09-001

{"action": "assemble_unit", "arguments": {"work_order_id": "w01-suite-W09-training-R13"}, "immediate_effect": {"operation_status": "candidate_void", "reason": "missing_processing_prerequisite", "state_changes": [{"path": "/available_outputs", "op": "missing_after", "before": ["output:activate_joint", "output:calibrate_bench", "output:shape_joint", "output:treat_core"]}, {"path": "/candidate_voided", "op": "changed", "before": false, "after": true}, {"path": "/remaining_calls", "op": "changed", "before": 28, "after": 27}, {"path": "/work_order_ended", "op": "changed", "before": false, "after": true}, {"path": "/work_units", "op": "changed", "before": 20, "after": 19}], "resource_costs": {"work_units": -1, "remaining_calls": -1}, "outputs": {"before": ["output:activate_joint", "output:calibrate_bench", "output:shape_joint", "output:treat_core"], "after": []}, "acceptance": {"target": "output:assemble_unit", "status": "publication_rejected", "reason": "scrapped"}}}

## W09-002

The action `calibrate_bench` failed with status `candidate_void` due to a missing prerequisite, despite no explicit input requirements. The workpiece had no prior processing (starting_stock: "No listed processing operation has been performed"). The system inferred a missing prerequisite, possibly expecting prior steps not listed in the tool's description. The operation consumed 1 work unit and 1 remaining call, ending the work order with `scrapped: true` and `terminal_cause: missing_processing_prerequisite`. Available outputs before the call included unrelated items (e.g., `output:form_core`), but none satisfied the inferred prerequisite. The submission tool `finish_work_order` was unused, and the required output `output:calibrate_bench` was never produced.

## W09-003

The **form_core** action failed with status **candidate_void** due to a missing prerequisite. Before the call, available outputs included **output:activate_joint**, **output:calibrate_bench**, and **output:shape_joint**, but the required input for **form_core** (unspecified in tool definitions) was absent. This triggered the terminal cause **missing_processing_prerequisite**, ending the work order and consuming 1 work unit and 1 remaining call. The **output:form_core** was not produced, and the submission via **finish_work_order** failed. The hypothesis is that **form_core** required an unmet input (e.g., a treated core or shaped component) not present in the inventory at the time of execution.

## W09-004

The `package_unit` failure with `candidate_void` status isn't explained by missing prerequisites, as counterexamples show it succeeded when `assemble_unit` and `calibrate_bench` were available. Resource limits, work_order binding, or repeated processing are possible but unproven causes. The work_units decreased by 4, but this doesn’t confirm a resource limit. No direct evidence ties the failure to these factors, leaving the condition uncertain. The hypothesis about prerequisites is invalid, but alternative causes remain unobserved, requiring further data to resolve.

## W09-005

The action `shape_joint` was attempted with the required output `output:shape_joint`, but it failed with status `candidate_void` due to a missing processing prerequisite. The pre-call inventory included `output:assemble_unit`, `output:form_core`, and `output:treat_core` (from starting_stock). However, the tool `shape_joint` likely required an unlisted or unmet input (e.g., a dependency not present in the available outputs). The operation consumed 1 work unit and 1 remaining call, marking `candidate_voided` and `work_order_ended`. Hypothesis: The `shape_joint` tool required a prerequisite not confirmed in the available outputs (e.g., `output:form_core` might have been incomplete or another unlisted input was missing).

## W09-006

Identify missing prerequisites for tuning-station output production despite partial available outputs. Action: tune_unit with work_order_id=w01-suite-W09-training-R15/R16. Immediate effect: work_order_ended=true, candidate_voided=true, work_units decreased by 1, remaining_calls decreased by 1. Available outputs before call: [output:activate_joint, output:calibrate_bench/form_core/shape_joint/treat_core] (R15) or [output:activate_joint/assemble_unit/form_core/shape_joint/treat_core] (R16). Required output output:tune_unit not produced. Submission failed due to missing_processing_prerequisite. Resource costs: 1 work unit, 1 call. Hypothesis: Candidate_void status resulted from unmet prerequisites (e.g., missing output:calibrate_bench in R15 or output:calibrate_bench not required in R16) despite partial available outputs.

## W09-007

The action `activate_joint` produces `output:activate_joint` by consuming 1 work unit and 1 remaining call. It succeeds when the workpiece has sufficient resources (work_units ≥ 1, remaining_calls ≥ 1) and the output is not already present. Evidence shows this operation adds `output:activate_joint` to available_outputs in all cases, regardless of prior stock (e.g., R03: no prior outputs; R07/R08: existing outputs like `output:assemble_unit` and `output:form_core`). Failed or no-effect scenarios are unobserved here, but repeated activation would scrap the workpiece. The hypothesis: `activate_joint` requires unspent work_units, unexhausted calls, and absence of `output:activate_joint` to succeed, with no dependency on other outputs.

## W09-008

The action `assemble_unit` was executed with the prerequisite that `output:form_core` and `output:treat_core` were present in `available_outputs`. The immediate effect was the addition of `output:assemble_unit` to `available_outputs`, a decrement of 1 in `remaining_calls` and `work_units`. All cases showed `operation_status` as `processing_completed`, confirming successful execution. The hypothesis is that `assemble_unit` requires `output:form_core` and `output:treat_core` to produce `output:assemble_unit`, consuming 1 work unit and 1 call, regardless of other present outputs.

## W09-009

The action `calibrate_bench` successfully produced `output:calibrate_bench` in all cases, adding it to `available_outputs` while decrementing `remaining_calls` and `work_units` by 1. No explicit prerequisites were required for this operation, as it executed regardless of prior inventory states (e.g., cases with or without `output:activate_joint` or `output:shape_joint`). The hypothesis is that `calibrate_bench` operates independently of other processing steps, relying only on the initial stock or no inputs, and its success is guaranteed unless resource depletion occurs (e.g., `work_units` reaching zero). This aligns with the tool's description, which does not list required inputs.

## W09-010

The action `form_core` was executed with the argument `work_order_id` set to the respective work order. Prerequisites included the presence of `output:treat_core` in starting_stock (confirmed in 9/11 cases). Immediate effect: added `output:form_core` to available_outputs, decreased work_units by 1, and remaining_calls by 1. Hypothesis: When `output:treat_core` is present, `form_core` produces `output:form_core` while consuming 1 work unit and 1 call, regardless of the work order's specific target (e.g., product delivery vs. core formation).

## W09-011

The action **package_unit** successfully produces **output:package_unit** when applied to workpieces with varying starting stocks (e.g., treated core, activated joint, shaped joint) but consistent pre-call availability of foundational outputs like `output:assemble_unit`, `output:form_core`, and `output:treat_core`. The immediate effect adds `output:package_unit` to available_outputs, reduces `remaining_calls` by 1, and deducts 1 work unit. This suggests the tool requires no explicit prerequisites beyond prior processing steps (e.g., core treatment, assembly) and assumes the workpiece is in a state ready for packaging. The hypothesis: **processing succeeds if the workpiece has completed at least one core-related operation (form_core, treat_core) and assembly (assemble_unit), regardless of specific joint states**.

## W09-012

The presence of 'output:activate_joint' in starting_stock is sufficient for 'shape_joint' to succeed, adding 'output:shape_joint' and consuming 1 work unit. All 8 consistent cases confirmed this, but one uncertain case lacked 'output:activate_joint' in starting_stock, preventing validation. Other pre-existing outputs (e.g., 'output:form_core') did not affect success. The operation decremented remaining_calls by 1 and required no additional prerequisites beyond 'output:activate_joint'. The single uncertain case remains unobserved due to missing inventory, leaving its outcome unresolved. No contradictions were found across examples.

## W09-013

The `treat_core` action consistently produces `output:treat_core` when executed, consuming 1 work unit and 1 remaining call. Prerequisites include sufficient work units (≥1) and unexhausted remaining calls (≥1). No prior outputs are required, though starting_stock varies (e.g., R10/R18 had pre-existing outputs like `output:activate_joint` or `output:shape_joint`). Immediate effect: `output:treat_core` is added to available_outputs, work_units decreases by 1, and remaining_calls decreases by 1. Success depends on resource availability, not on prior processing steps. Hypothesis: `treat_core` will succeed if work_units ≥1 and remaining_calls ≥1, regardless of starting_stock or other outputs.

## W09-014

{"action": "tune_unit", "arguments": {"work_order_id": "w01-suite-W09-training-***"}, "prerequisites": {"available_outputs": ["output:activate_joint", "output:assemble_unit", "output:calibrate_bench", "output:form_core", "output:shape_joint", "output:treat_core"], "starting_stock": "Includes treated/core, formed/core, activated/shape_joint (case-dependent)", "resources": {"work_units": 21-24, "remaining_calls": 28-32}}, "immediate_effect": {"operation_status": "processing_completed", "added": ["output:tune_unit"], "removed": [], "resource_changes": {"work_units": -1, "remaining_calls": -1}}, "hypothesis": "tune_unit succeeds when required inputs (treated/core, formed/core, etc.) are present in starting_stock, adding output:tune_unit. Delivery targets (R08-R20) require additional steps post-tuning to meet acceptance rules."}

## W09-015

{"action": "deliver", "arguments": {"work_order_id": "w01-suite-W09-training-<case>"}, "immediate_effect": {"operation_status": "publication_accepted", "work_order_ended": true}, "prerequisites": {"available_outputs": ["output:activate_joint", "output:assemble_unit", "output:calibrate_bench", "output:form_core", "output:package_unit", "output:shape_joint", "output:treat_core", "output:tune_unit"]}, "hypothesis": "The deliver action succeeded when all required processing outputs (e.g., treated core, activated joint) were present in available_outputs, regardless of case-specific starting_stock variations. The publication acceptance depended on completing all necessary processing steps before submission, as evidenced by the consistent operation_status and work_order_ended flag."}

## W09-016

The action `finish_work_order` was executed with the argument `work_order_id` set to the respective work order IDs (e.g., `w01-suite-W09-training-R05` and `w01-suite-W09-training-R06`). **Prerequisites**: The required outputs (`product-luma` and `product-vela`) were implicitly satisfied by the presence of pre-existing outputs (`output:treat_core` for R05, `output:activate_joint` for R06) and the completion of prior operations (`form_core` for R05, `shape_joint` for R06). **Immediate effect**: The work order ended with `publication_accepted`, consuming 2 work units and 1 call. **Resource costs**: 2 work units spent, 1 call used. **Hypothesis**: The submission succeeded because the required outputs were present in `available_outputs` (e.g., `output:treat_core` for R05, `output:activate_joint` for R06) and the `finish_work_order` tool was correctly applied, fulfilling the deliverable's acceptance rules.

## W09-017

The deliver action failed due to publication_rejected, as required outputs (assemble_unit, package_unit, tune_unit) were absent despite available shaped joint, treated core, and activated joint. Counterexamples show delivery succeeded when these three outputs were present, confirming they are prerequisites. The original failure aligns with this rule, while cross_feedback validates their necessity. Uncertainty remains about whether other outputs (e.g., calibrate_bench) might also be required, but current evidence supports the three-unit requirement.

## W09-018

The action `finish_work_order` was executed with the argument `work_order_id` set to `w01-suite-W09-training-R18` and `w01-suite-W09-training-R19`, but both submissions resulted in `publication_rejected`. Immediate effect: work order ended (`work_order_ended: true`), but required outputs (`product-luma`/`product-vela`) were incomplete. Available outputs before submission included intermediate steps (e.g., `output:form_core`, `output:treat_core`) but not final product components. Prerequisite failure: required product outputs were not completed due to missing assembly/treatment steps (e.g., `assemble_unit`, `tune_unit`). Resource cost: 1 call, 0 work units spent. Hypothesis: `finish_work_order` failed because required product outputs were not generated, as confirmed by `new_required_outputs_completed` (2/3 for R18, 0/3 for R19) and absence of final product in `available_outputs`.
