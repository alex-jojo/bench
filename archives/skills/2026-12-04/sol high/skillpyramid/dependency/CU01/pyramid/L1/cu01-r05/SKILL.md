---
name: dependency-cu01-cu01-r05
description: |
  Complete a Glyph installation order using the verified Runtime-first route without assuming Runtime is required.
---

# Glyph Installation: Use the Verified Route

## Purpose
Produce `glyph_ready` and submit the work image using the route verified from empty starting stock.

## When to Use
Use this route for a `glyph_ready` order with empty starting stock and at least two work units.

## Inputs / Expected Context
- The requested outputs, `starting_stock`, and the remaining work units.
- The verified trace: Runtime succeeded from empty stock; inspection confirmed that Runtime was the only ready output and completed installation; Glyph then succeeded, and submission was accepted.

## Workflow
1. For the verified empty-stock order, plan `install_runtime` → `install_glyph` → `submit_installation`.
2. Before each proposed installation, apply the readiness check and use its decision and updated ready set.  
   [reuse skill: check-installation-readiness | when: a route step proposes an installation | provides: a skip, proceed, or withhold decision and a readiness update on confirmed success]
3. Omit the trace’s inspection when the starting state is already known. It confirmed readiness but did not change it. The verified route then takes three calls, including submission, and two work units.
4. Submit as soon as all requested outputs are ready.

## Verification
Confirm `glyph_ready` before submitting and check that submission is accepted. No other component output besides Runtime was present before Glyph installation or added before acceptance.

## Constraints / Guardrails
Runtime was sufficient preparation, but the trace does not establish that it was necessary. Direct Glyph installation from empty stock was not tested, so the three-call route is not a proven minimum. On future orders, install only missing components needed for the requested outputs, and reorder installations only when they are known to be independently legal.

## Output
An accepted work image with `glyph_ready`.
