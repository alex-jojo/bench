---
name: CO-co10-h03
description: |
  Provisional Skill for Path Interpretation using shared payments directory check
---

### Provisional Skill for Path Interpretation

**Observation**:  
When a file path starts with `sdk/tests/payments/`, the correct team is **@example/payments** as confirmed by feedback. This is now handled via a shared atomic capability.

**Key Rule**:  
- [reuse skill: check-immediate-payments-directory | when: path starts with `sdk/src/payments/` or `sdk/tests/payments/` | provides: team assignment to @example/payments]  
- This shared rule overrides other conditions like **b** (test path) or **f** (filename suffixes).

**Unresolved Alternatives**:  
- No evidence rules out **@example/sdk-tooling** or **@example/core** for this path, but **@example/payments** remains the only consistent label.

**Instance-Specific Guidance**:  
- Delegation to the shared skill ensures consistent evaluation of paths under `sdk/src/payments/` or `sdk/tests/payments/`.  
- Avoid assuming **@example/quality** for test files in `payments/` unless explicitly indicated by other conditions.

**Cited Trajectory**:  
- **H03**: Confirmed that `sdk/tests/payments/...` maps to **@example/payments** via shared rule.

--- SKILL 2 ---
name: check-immediate-payments-directory
description: Determine team ownership based on immediate payments directory in SDK paths

# Check Immediate Payments Directory

## Purpose
Identify if a file path starts with `sdk/src/payments/` or `sdk/tests/payments/` to assign ownership to **@example/payments**, overriding all other conditions.

## When to Use
Use when evaluating file paths in the `sdk/src/` or `sdk/tests/` directories to determine team ownership.

## Inputs / Expected Context
- File path string to evaluate
- No prior context required

## Workflow
[reuse skill: check-immediate-payments-directory | when: path starts with sdk/src/payments/ or sdk/tests/payments/ | provides: immediate payments directory check]
1. Split the file path on `/` to identify directory components
2. Check if the path starts with `sdk/src/payments/` or `sdk/tests/payments/`
3. If true, assign **@example/payments** immediately
4. Ignore deeper directory components (`v2`, `generated`, `models`) and file extensions (`.py`, `.ts`, etc.)

## Verification
- Confirm path starts with `sdk/src/payments/` or `sdk/tests/payments/`
- Validate that deeper components like `v2` or `models` do not override this decision
- Ensure no other conditions (filename patterns, generated directories) are considered

## Constraints / Guardrails
- Only applies to paths directly under `sdk/src/` or `sdk/tests/`
- Does not consider nested directories or file extensions
- Takes precedence over all other team assignment rules

## Output
Team label **@example/payments** if condition is met, otherwise pass to next evaluation step
