---
name: dependency-w01-r02
description: |
  Provisional skill: Complete a formed-core local order
---

# Provisional skill: Complete a formed-core local order

When `output:treat_core` is supplied and `output:form_core` is missing, run `form_core` once, then submit with `finish_work_order`. Reuse the supplied output; skip inspections when starting stock and processing feedback already establish what is available.

**Evidence:** Step 1 found only `output:treat_core` and no operations completed on the order. Step 2 produced `output:form_core` in one work unit and retained the treated output. Step 3 confirmed that only `form_core` had run. Step 4 accepted the local order. The run succeeded but took four calls against a two-call minimum because of the two inspections.

**Limits:** Treated stock did not already satisfy the formed-core target. No other listed output was needed for forming or local acceptance in this state. The run does not show whether forming requires the treated output or can also succeed without it, nor does it establish the prerequisites for `treat_core` or other stations, or the acceptance rules for product or delivery orders. For other targets, use the applicable prerequisites and acceptance rule; do not probe by repeating processing or attempting it with missing inputs.
