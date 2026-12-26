---
name: dependency-cu01-cu01-r20
description: |
  Use the observed Glyph → Font → Text route for a Text-only work order with Runtime-only stock.
---

# Install Text from Runtime-Only Stock

## Purpose
Produce `text_ready` and submit without installing unrelated components.

## When to Use
Use this route when `starting_stock` contains only `runtime_ready` and the only requested output is `text_ready`.

## Inputs / Expected Context
The work order’s `starting_stock`, `required_output`, and any successful installation receipts for the current image.

## Workflow
1. Follow the observed route: Glyph → Font → Text.
   [reuse skill: check-installation-readiness | when: before each proposed install and after its receipt | provides: skip, proceed, or withhold decision and readiness update on success]
2. Use `inspect` only if it resolves uncertainty about the current state; it still costs a call.
3. Once every requested output is ready, call `submit_installation`. Do not install PDF for this order.

## Verification
The trace confirmed `text_ready` after the three installations, without PDF or any other installation. For the same stock and target, those three installs plus submission form a four-call plan. No submission occurred in the trace, so acceptance was not observed, and a shorter installation path was not ruled out.

## Constraints / Guardrails
Glyph succeeded before Font, so Font was not a Glyph prerequisite under these conditions. Font-first was not tested, so the two steps are not established as independent. The trace does not isolate which of Runtime, Glyph, and Font are necessary for Text.

A subsequent PDF attempt voided the image for a missing processing prerequisite even though Runtime, Glyph, Font, and Text were ready. That state was insufficient for PDF, and the receipt did not identify what was missing.

## Output
A work image submitted for the Text-only order after `text_ready` is confirmed.
