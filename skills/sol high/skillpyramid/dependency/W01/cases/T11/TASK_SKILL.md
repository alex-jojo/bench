# Plan Stock-Aware Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Meet the current delivery acceptance rule without reprocessing supplied outputs, running unrelated stations, or spending calls on redundant inspections.

## Possible Strategies
Work backward from every output named in the delivery acceptance rule. For each missing output, identify its producer and trace that station's confirmed inputs. Stop tracing a branch when its output is already available, but check separately for any outputs the acceptance rule requires directly. Count shared prerequisites once and schedule only the missing operations. If all acceptance outputs are already present, submit directly.

A verified route can substitute for explicit dependency planning only if it applies to the current target, station rules, and stock. A legal prefix shows what can run, not what must run for delivery.

## Retrieved Lessons
- The stock-aware planning skill distinguishes available outputs from operations completed during this order. Formed and treated core are separate outputs; both are supplied here, so neither needs to be produced again.
- A local tuning trace with the same core stock verified `activate_joint` → `shape_joint` → `assemble_unit` as a legal prefix under its rules. An immediate `tune_unit` attempt then scrapped the workpiece for a missing input. The prefix does not establish direct dependency edges or show that delivery requires all three steps.
- Nova traces succeeded at tuning with calibration present and no packaging. That is evidence for those runs, not proof that calibration is required for this delivery or that packaging can be skipped. A retrieved delivery summary mentions packaging only as part of an inferred continuation, not a verified route for this stock.

## Execution Checklist
1. Credit `output:form_core` and `output:treat_core` from starting stock. Omit `form_core` and `treat_core`. This order specifies `deliver`; `finish_work_order` is for local or product submission and is not a substitute.
2. Establish the full delivery acceptance set and applicable station inputs from current rules or matching verified evidence. `required_output: delivered` identifies the outcome, not the station outputs checked at submission. The supplied action descriptions identify producers but do not give the missing rules.
3. Build the deduplicated list of missing operations. Each processing tool produces its matching `output:<tool name>`; use `activate_joint`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, or `package_unit` only when its output is needed directly or as a confirmed prerequisite. For \(N\) missing operations, budget \(N\) work units and \(N+1\) calls, plus any necessary inspection calls. This order starts with 24 work units and 32 calls.
4. Before each processing call, verify that the output is still missing, the operation has not been completed, all required inputs are available, and at least one work unit remains. After success, update the plan from `available_outputs`. Use `inspect` only when uncertainty about outputs, completed operations, or resources affects the next decision. Its `episode_completed_operations` excludes processing done before the order, so absence from that list does not negate starting stock.
5. Once every delivery acceptance output is confirmed present, call `deliver` once. Success is the delivery acceptance response, not the completion of a station.

## Cautions
Do not probe unknown prerequisites with processing. A repeated operation or an attempt with a missing prerequisite scraps the only workpiece. With no work units left, processing has no effect but still costs a call. Inspection is not documented to reveal station inputs or acceptance rules, and submission is terminal. If the rules remain unresolved, do not guess a route from station names or borrow one from a different target.

Current observations and environment feedback always override this skill.