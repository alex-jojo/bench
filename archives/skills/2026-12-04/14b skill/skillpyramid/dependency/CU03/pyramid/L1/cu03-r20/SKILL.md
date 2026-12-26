---
name: dependency-cu03-cu03-r20
description: |
  Text Installation Prerequisites with Dependency Management
---

# Text Installation Prerequisites

## Purpose
Ensure text_ready is achieved through validated prerequisite installation using shared dependency management

## When to Use
When preparing to install text components with known dependencies on font and glyph

## Inputs / Expected Context
- Starting stock containing runtime_ready
- Required output of text_ready
- Available outputs from inspect operation

## Workflow
1. [reuse skill: prerequisite-dependency-management | when: installing text with dependencies | provides: validated prerequisite sequence]
2. Submit immediately when text_ready is confirmed in available_outputs

## Verification
Confirm text_ready is present without image voiding and no untested dependencies remain

## Constraints / Guardrails
- Only install font, glyph, and text components as per dependency chain
- Reuse existing runtime_ready without reinstallation
- Avoid speculative installation of screen or other unrelated components

## Output
Work image with text_ready ready and all dependencies properly validated
