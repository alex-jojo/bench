---
name: dependency-cu01-cu01-r04
description: |
  Choose a supported installation route for the requested outputs and submit as soon as they are ready.
---

# Install Only What the Work Order Needs

## Purpose
Complete the work order without installing components outside the supported route to `required_output`.

## When to Use
Use when planning from supplied outputs, especially for a Font-only order on a Runtime-only image.

## Inputs / Expected Context
The work order’s `required_output`, `starting_stock`, successful installation receipts, and applicable prerequisite evidence.

## Workflow
1. Plan only the missing installations needed to reach `required_output`. Reorder steps only when they are known to be independent.
2. Apply the readiness check at each proposed step:
   [reuse skill: check-installation-readiness | when: evaluating a proposed installation and its receipt | provides: skip, proceed, or withhold decision and confirmed readiness update]
3. For a Font-only order starting with only `runtime_ready`, the demonstrated route installs Glyph first, then Font. Install Glyph produced `glyph_ready` with only Runtime supplied; Install Font produced `font_ready` with Runtime and Glyph ready. This is a working route, not proof that Glyph is mandatory or that Runtime is a direct Font prerequisite. Installing Font directly from Runtime alone was not tested.
4. Submit as soon as every requested output is ready. The demonstrated Font-only route takes two installation calls; submission would be the third. Do not install Text after Font is ready for a Font-only order.

## Verification
Confirm that every requested output is ready before submitting. In the recorded Font-only episode, step 3 successfully installed Text, but Font was already ready. No submission was attempted, so the episode neither confirms delivery nor shows that the extra Text would cause rejection.

## Constraints / Guardrails
Do not infer PDF installability from Text readiness. At step 4, Install PDF voided the image with a missing-prerequisite failure despite Runtime, Glyph, Font, and Text all being ready. That set was insufficient under the recorded conditions; the failure does not identify the missing prerequisite or rule out PDF once it is supplied.

## Output
A submitted work image with all requested outputs ready and no installations beyond the supported route.
