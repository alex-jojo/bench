---
name: dependency-cu07-cu07-r17
description: |
  Screen installation with prerequisite validation via sequence management
---

# Screen Installation with Prerequisite Validation

## Purpose
Achieve screen_ready by delegating component installation sequence management to a shared atomic skill that validates dependencies and installation order

## When to Use
When installing Screen component requiring Runtime, Glyph, Font, Text, and Layout prerequisites in specific sequence

## Inputs / Expected Context
- Starting stock with runtime_ready
- Required_output: screen_ready
- Available_outputs list
- Remaining work units

## Workflow
1. [reuse skill: component-installation-sequence-management | when: managing installation sequence | provides: validated component installation]
2. Submit when screen_ready appears in available_outputs

## Verification
Confirm screen_ready in available_outputs with no image voiding during sequence execution

## Constraints / Guardrails
- Must use shared sequence management for dependency validation
- Cannot install Screen directly without prerequisites
- Must submit only when screen_ready is confirmed
- Work units must suffice for sequence execution

## Output
screen_ready achieved through validated installation sequence with all prerequisites satisfied
