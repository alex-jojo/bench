---
name: key-color-configuration-rearrangement
description: |
  High-level pattern for key press actions based on inspected color card configurations
---

# Key-Color Configuration-Dependent Rearrangement

## Purpose
This abstract skill captures the shared structural logic where key actions (K1/G, K2/B, K3/R) trigger specific card rearrangements that depend on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the inspected color's cards.

## When to Use
When performing key presses in tasks involving card rearrangement based on color-specific spatial configurations.

## Inputs / Expected Context
- Current queue state with six distinct cards
- Inspection color assigned to the chosen key (K1: G, K2: B, K3: R)
- Observed spatial configuration of the inspected color's cards (BOTH_LEFT, BOTH_RIGHT, SPLIT)

## Workflow
1. Identify the inspection color based on the pressed key
2. Determine the spatial configuration of the two cards of that color
3. Apply the configuration-specific rearrangement rule associated with the key
4. Execute the rearrangement while maintaining consistency within the trajectory

## Verification
Confirm that the rearrangement matches the expected outcome for the specific key-color configuration pair, as validated through trajectory-specific testing.

## Constraints / Guardrails
- The same key and configuration will consistently apply the same rearrangement rule within a single trajectory
- Rules may vary across different trajectories but follow the configuration-dependent pattern
- Does not replace lower-level skills that implement specific rearrangement rules

## Output
A generalized framework for understanding how key presses interact with card configurations, enabling the composition of specific implementation skills for different trajectories.
