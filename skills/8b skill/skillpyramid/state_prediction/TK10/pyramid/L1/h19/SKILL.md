---
name: state-prediction-tk10-h19
description: |
  Defines valve-comparison delta rules and delegates delta application to a shared atomic skill
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **Valve V1 (A & B):**
  - *Comparison Case HIGH (A > B):* Delta = `[+1, 0, -1, +1]`  
    *(Applies to all four tanks: A increases by 1, B unchanged, C decreases by 1, D increases by 1.)*
- **Valve V2 (B & C):**
  - *Comparison Case LOW (B < C):* Delta = `[0, 0, 0, +1]`  
    *(Applies to all four tanks: D increases by 1.)*
- **Valve V3 (C & D):**
  - *Comparison Case HIGH (C > D):* Delta = `[0, +1, -1, 0]`  
    *(Applies to all four tanks: B increases by 1, C decreases by 1.)*

**Unresolved Cases:**
- **Valve V1:** No evidence for *EQUAL* or *LOW* comparison cases.  
- **Valve V2:** No evidence for *HIGH* or *EQUAL* comparison cases.  
- **Valve V3:** No evidence for *EQUAL* or *LOW* comparison cases.  

**Observations:**
- The trajectory (ID: H19) demonstrates that deltas are applied simultaneously to all four tanks, regardless of the valve's direct connections.  
- The final state `[11, 3, 2, 11]` does not match the goal `[10, 3, 3, 11]`, indicating the budget was exhausted (7 steps used).  
- The rules are inferred from the single example per valve-comparison pair in the trajectory, leaving other cases untested.  

**Note:** This skill is limited to the observed cases. Unresolved scenarios require additional data.

## Purpose
Defines specific delta rules for valve-comparison pairs and delegates delta application to a shared atomic skill.

## When to Use
- When applying delta vectors based on observed valve-comparison patterns
- After determining the valve and comparison case

## Inputs / Expected Context
- Valve identifier (V1, V2, V3)
- Comparison case (HIGH, EQUAL, LOW) derived from tank levels
- Delta vector [ΔA, ΔB, ΔC, ΔD] for the valve-comparison pair

## Workflow
1. Identify the valve and comparison case from the current state
2. Retrieve the corresponding delta vector from the rules
3. [reuse skill: delta-vector-application | when: apply delta vector | provides: delta application]
4. Track budget usage and verify state transitions

## Verification
- Confirm delta vector matches the valve-comparison rule
- Verify the shared skill correctly applies the delta
- Check budget tracking and state transition accuracy

## Constraints / Guardrails
- Only applies to documented valve-comparison pairs
- Requires pre-defined delta vectors for each case
- No partial updates; full delta application is required

## Output
- New state [A', B', C', D'] with updated levels after delta application
- Budget usage tracking
