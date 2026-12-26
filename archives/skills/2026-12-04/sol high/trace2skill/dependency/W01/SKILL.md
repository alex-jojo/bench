---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


- **Plan from the current target.** For a local order, use the named output; for a product or delivery order, use every output in its acceptance rule. Trace missing outputs backward through their producers' prerequisites, stopping at any available output. `starting_stock` satisfies targets and prerequisites even if its producers do not appear in the current log. Skip unrelated work, including calibration when it is not required.
- **Establish dependencies from evidence.** Use the current rules and applicable histories, not station names, apparent production order, or another order's endpoint. A successful sequence was legal with the stock available at the time; it does not prove that adjacent operations depend on each other. A missing-prerequisite failure shows that the pre-call stock was insufficient but does not identify the missing input unless the error names it. If a prerequisite or acceptance requirement remains unclear, seek clarification when possible or report the uncertainty; never probe with processing or submission.
- **Check readiness before processing.** Run only needed operations, once each and in prerequisite order. Before each call, confirm that the operation has not completed, its output is still needed and missing, and every required input is available. Assembly success alone does not establish tuning or packaging readiness; if packaging requires `output:tune_unit`, wait until that output is available. Track stock from `starting_stock` and the `available_outputs` returned by successful calls. Use `inspect` only if it can resolve an inventory or completion uncertainty that affects the next action; it does not establish dependency rules.
- **Submit as soon as the target is met.** Verify that every required output is available, then call the specified submission tool once, without extra processing or inspection. This applies even if starting stock already meets the target. Neither the number of successful calls nor the last successful operation proves acceptance: tuning alone is insufficient if delivery also requires a missing `output:package_unit`, and producing the final required output does not submit the order.
