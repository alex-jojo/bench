---
name: state-prediction-q09-h01
description: |
  Skill: Apply color-specific rearrangement rules using position-based case detection framework
---

## Skill: Apply color-specific rearrangement rules using position-based case detection framework

### Supported Rules
- **K1 (Red)**:  
  - **Split**: Move right Red card to position 1, left Red card to position 3.  
  - **Both-left**: Move right Red card to right half.  
  - **Both-right**: Move left Red card to left half.  

- **K3 (Green)**:  
  - **Split**: Move left Green card to position 2, right Green card to position 6.  
  - **Both-left**: Move right Green card to right half.  
  - **Both-right**: Move left Green card to left half.  

### Unresolved Case
- **K2 (Blue)**:  
  - **Split**: No observed change in Blue card positions (positions 4 and 6) after pressing K2. This may indicate an untested rule or stable state.  

## Workflow
1. [reuse skill: position-based-rearrangement | when: determine case | provides: position-based case detection]  
2. Apply color-specific movement rules based on identified case type:  
   - For **K1 (Red)**:  
     - Split: Move right card to position 1, left card to position 3  
     - Both-left: Move right card to right half  
     - Both-right: Move left card to left half  
   - For **K3 (Green)**:  
     - Split: Move left card to position 2, right card to position 6  
     - Both-left: Move right card to right half  
     - Both-right: Move left card to left half  
   - For **K2 (Blue)**: Follow trajectory-specific rules (see unresolved case)  

## Verification
Confirm card positions match expected rearrangement patterns for the identified case and color-specific rules.  

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills.  
- Always apply the same rule for a given key and case.  
- Actions that leave the queue unchanged still cost an action.  

## Output
Rearranged queue with cards moved according to position-based case detection (via shared framework) and color-specific logic for the identified case.
