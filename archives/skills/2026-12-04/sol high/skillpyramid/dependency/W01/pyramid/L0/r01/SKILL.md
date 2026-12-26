---
name: dependency-w01-r01
description: |
  Complete a local treated-core order
---

# Complete a local treated-core order

For a local order requiring `output:treat_core`, reuse it if it is in `starting_stock` and submit directly with `finish_work_order`. If starting stock has no listed outputs and at least one work unit is available, run `treat_core` once, then submit. That route takes **two calls and one work unit**. Skip inspections when the starting stock and processing response already establish what is available.

**Evidence:** Step 1 confirmed empty output stock and no completed operations. Step 2 successfully produced `output:treat_core` directly, and step 4 accepted it. The inspections at steps 1 and 3 were legal but unnecessary: the order succeeded in four calls against a recorded minimum of two.

**Scope:** The run rules out `form_core` or any other listed processing output as a prerequisite for `treat_core` under the recorded starting conditions. It does not rule out reliance on supplied raw stock or baseline resources, show whether later stations require the treated core, or establish any product or delivery acceptance rule. For other targets, verify their prerequisites rather than probing with processing calls: a missing input or repeated operation scraps the workpiece.
