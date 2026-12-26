---
name: enable-main-lighting-on-room-ready
description: |
  Enable main lighting as a foundational requirement for room readiness
---

# Enable Main Lighting on Room Ready

## Purpose
Handle baseline lighting activation for all meeting types through a shared atomic capability

## When to Use
When the room is being configured for any meeting type (training, presentation, etc.)

## Inputs / Expected Context
- Room readiness state (implicit trigger for execution)
- No specific attributes required beyond general room setup

## Workflow
[reuse skill: enable-main-lighting-on-room-ready | when: room readiness state detected | provides: main lighting activation]
1. Enable device "a" (Main lighting) using enable_device("a")

## Verification
- The on-list must contain "a" (Main lighting) after execution
- Device status shows "a" as enabled

## Constraints / Guardrails
- Only applicable during initial room setup
- Cannot be used to disable main lighting once enabled
- Must be executed before any other device-specific configurations

## Output
Main lighting (device "a") is enabled and ready for use
