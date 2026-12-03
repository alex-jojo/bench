---
name: dependency-cu01-cu01-r13
description: |
  Follow the verified Runtime → Glyph → Raster → Print route for a Print work order and submit when the requested outputs are ready.
---

# Install Print without risking the image

## Purpose
Deliver `print_ready` using a verified installation order without risking the work image.

## When to Use
Use this route for a work order requesting `print_ready` from an empty image. For a future order with supplied stock, use the route as evidence, not as a fixed script.

## Inputs / Expected Context
The requested outputs, `starting_stock`, successful installation receipts, and the available calls and work units.

## Workflow
1. Use **Runtime → Glyph → Raster → Print → Submit** as the verified route from empty stock. For future orders, install only missing outputs needed for the goal, in a supported order. Reorder steps only when their independence is established.
2. For each proposed installation, delegate the readiness check and receipt-based update:
   [reuse skill: check-installation-readiness | when: evaluating a proposed installation and processing its receipt | provides: a skip, proceed, or withhold decision and a confirmed readiness update]
3. Reserve one call for submission. Submit once all requested outputs are ready.

## Verification
In the verified run, all four installations succeeded and added their named outputs. Submission returned `publication_accepted`. The run took five calls and four work units, with no inspection.

Runtime installed from empty stock; Glyph installed with Runtime ready; Raster installed with Runtime and Glyph ready; Print installed with all three ready. No other listed component was supplied or installed, so none was required to install or deliver Print under those conditions.

## Constraints / Guardrails
The trace establishes sufficiency, not necessity: earlier outputs could be direct prerequisites, indirect prerequisites, or unnecessary for a later step. Shorter routes and other orders were not tested. Five calls is a verified count, not a proven minimum.

Inspect only when it resolves uncertainty about state or resources. An `invalid_action_format` receipt means no action executed.

## Output
A submitted work image with `print_ready` and any other requested outputs ready.
