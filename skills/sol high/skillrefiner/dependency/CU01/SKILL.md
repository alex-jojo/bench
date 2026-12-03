---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

## Verified routes
Under the conditions of the recorded empty-stock orders, use the prefix ending at the requested component:

- Runtime → Glyph → Font → Text → Screen → Preview
- Runtime → Glyph → Font → Text → Layout → PDF → Export
- Runtime → Glyph → Raster → Print

These prefixes establish sufficient installation sequences under matching rules. They do not establish that every earlier component is a prerequisite, that the order is mandatory, or that the route is shortest for a different starting stock. A successful prefix does not validate an extension that was never demonstrated.

## Execute the work order
1. Track ready outputs from `starting_stock` and successful installation receipts. Before each install, check `required_output`. If every requested output is ready, submit immediately without inspecting or installing anything else.
2. Reuse ready outputs and never reinstall them. For multiple targets, share overlapping steps. Install only missing steps needed on a verified route to a still-missing target, and use a shorter route when the applicable rules or comparable histories establish that it is legal.
3. Before installing, verify that the applicable rules or a successful trace under matching conditions establish that the current ready set is sufficient. A successful install from an equal or smaller ready set is evidence under the same rules; success on a different branch is not. Never use an irreversible install to test a guess or infer a specific missing prerequisite from a receipt that does not name it.
4. Inspect only when the ready outputs or remaining resources are uncertain and the result would affect the next action. Inspection reports state; it does not establish an unknown dependency.
