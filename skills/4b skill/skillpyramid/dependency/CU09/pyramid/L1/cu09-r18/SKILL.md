---
name: dependency-cu09-cu09-r18
description: |
  Handles failed screen_ready installation by leveraging a standardized component sequence workflow
---

# Failed Screen Installation Resolution

## Purpose
Resolve failed screen_ready installation by enforcing a standardized component installation sequence to meet prerequisites

## When to Use
When screen_ready installation fails due to missing dependencies and a standardized sequence is required

## Inputs / Expected Context
- Failed screen_ready installation state
- Available outputs from current image
- Required component sequence for screen_ready

## Workflow
1. [reuse skill: sequential-component-installation | when: target output requires component sequence | provides: installed components in order]
2. Verify screen_ready is now available
3. Submit installation when screen_ready is confirmed ready

## Verification
- screen_ready must be present in available_outputs
- All required components in sequence must be installed
- No irreversible failures in installation process

## Constraints / Guardrails
- Must follow exact component sequence from shared skill
- Cannot install components outside the defined sequence
- Submit only when screen_ready is confirmed ready
- Any missing component in sequence voids the image

## Output
Successful installation of screen_ready with all required component dependencies met
