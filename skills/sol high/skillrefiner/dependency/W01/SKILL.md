---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Plan from the target and starting stock
- Treat every output in `starting_stock` as already available, even if its producing operation is absent from the current order history. Never rerun a station to recreate a supplied or completed output.
- Work backward from the acceptance rule. A local order requires its named output; a product or delivery order requires every output in its acceptance rule. For each missing output, identify the station that produces it and recursively account for its missing prerequisites. Stop tracing any branch at an output already available. Run only the missing operations, in an order that satisfies their prerequisites.
- Use a verified route when the target, starting stock, and applicable rules match. A passing trace establishes that its complete route worked in that configuration; it does not establish that every step was necessary, that the observed order was the only legal one, or that a successful prefix makes the next action safe. Use the applicable rules to determine what is mandatory. A call-count discrepancy can flag a gap but cannot identify the missing output.

## Validated local paths
If the named local output is already available, call `finish_work_order` immediately. Otherwise, each path below is verified for the listed starting stock under the recorded rules. Run the named station once, then call `finish_work_order` once the target output is available:

- No listed outputs, target `output:treat_core`: `treat_core`.
- No listed outputs, target `output:activate_joint`: `activate_joint`.
- No listed outputs, target `output:calibrate_bench`: `calibrate_bench`.
- Only `output:treat_core`, target `output:form_core`: `form_core`.
- Only `output:activate_joint`, target `output:shape_joint`: `shape_joint`.

## Validated product recipes
These five-call routes apply to the stated target and starting stock under the recorded rules:

- `product-luma`, only `output:treat_core` supplied: `form_core` → `activate_joint` → `shape_joint` → `assemble_unit` → `finish_work_order`.
- `product-nova`, `output:form_core`, `output:calibrate_bench`, and `output:treat_core` supplied: `activate_joint` → `shape_joint` → `assemble_unit` → `tune_unit` → `finish_work_order`. Reuse the supplied calibration; packaging is not part of this product route.

## Check before each call
- Before processing, verify that the station's prerequisites are established and present. For W01, check for both `output:assemble_unit` and `output:calibrate_bench` before `tune_unit`, and for `output:tune_unit` before `package_unit`. These are required checks, not exhaustive input lists. Do not add calibration to unrelated routes just because it appears in a successful trace.
- Before submission, verify that every output required by this order's acceptance rule is present. For W01 delivery, `output:package_unit` must be present; tuning alone is not enough. Use `finish_work_order` for local and product orders and `deliver` for delivery orders. Submit as soon as acceptance is established.
- Skip inspection when starting stock and successful tool results already establish inventory. Inspect only to resolve an inventory uncertainty that affects the next action. Resolve rule uncertainty from the public rules and histories that share the current rules; if readiness remains unverified, do not use irreversible processing or submission to test a guess.
