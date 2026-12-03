---
name: dependency-cu01-cu01-r01
description: |
  Plan and submit locked-component installations using the verified Export route and its observed prerequisite evidence.
---

# Plan Locked-Component Installations

## Purpose
Deliver the requested outputs without installing unrelated components or assuming that a successful route is minimal.

## When to Use
Use for supplier-locked component orders, particularly when Export is the only requested output and the image starts with empty stock.

## Inputs / Expected Context
The requested outputs, `starting_stock`, successful installation receipts, and any confirmed `available_outputs` or resource information.

## Workflow
1. Plan only the installations needed for the requested outputs and reserve one call for `submit_installation`.
2. For an Export-only order with empty stock, follow the verified route: Runtime → Glyph → Font → Text → Layout → PDF → Export. All seven installs succeeded, and submission was accepted on the eighth call. This route used seven work units and is not a proven minimum.
3. [reuse skill: check-installation-readiness | when: before each proposed installation and after its receipt | provides: skip ready outputs, withhold steps without sufficient prerequisite evidence, and update readiness only after confirmed success]
4. Inspect only if it resolves uncertainty about current outputs or resources. Inspection costs one call but no work units.
5. Submit as soon as all requested outputs are ready.

## Verification
Use successful receipts to confirm that each installation produced its named output. Only an accepted submission confirms delivery.

## Constraints / Guardrails
Runtime installed with no listed outputs ready. Glyph installed with only Runtime ready, so Font was not required before Glyph in this run. Whether Glyph needed Runtime, whether Font needed Glyph, and which earlier outputs the later installations needed remain untested. Each observed prefix was sufficient for its next step; it does not establish a chain of necessary dependencies. Reorder only steps known to be independent.

Preview, Print, Raster, and Screen were absent throughout the verified Export route and were not needed to install or deliver Export by that route. Their prerequisites, shorter Export routes, and other orderings remain untested.

## Output
An accepted submission for the requested outputs.
