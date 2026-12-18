---
name: state-prediction-q06-h14
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **K1 (Color: G)**
- **BOTH_RIGHT**: Rotates the first three positions to the right by one.  
  - Example: `["B5", "R37", "B73", "G67", "R21", "G40"]` → `["B73", "B5", "R37", "G67", "R21", "G40"]` (Step 1).  
  - Repeated application cycles the first three positions.  

#### **K3 (Color: R)**
- **BOTH_LEFT**: Moves both R cards to the right half (positions 4–6).  
  - Example: `["R21", "G40", "R37", "B73", "B5", "G67"]` → `["B5", "G40", "R37", "B73", "R21", "G67"]` (Step 5).  
- **BOTH_RIGHT**: Moves both R cards to the left half (positions 1–3).  
  - Example: `["G40", "R37", "B73", "B5", "G67", "R21"]` → `["R21", "G40", "R37", "B73", "B5", "G67"]` (Step 4).  
- **SPLIT**: Swaps positions of the two R cards, moving the left R to the right half and the right R to the left half.  
  - Example: `["R37", "B73", "B5", "G67", "R21", "G40"]` → `["G40", "R37", "B73", "B5", "G67", "R21"]` (Step 3).  

#### **Unresolved Cases**
- **K2 (Color: B)**: No observed steps or transitions involving K2. Rules cannot be inferred.  
- **K3 in SPLIT**: Ambiguous behavior (e.g., Step 6: `["B5", "G40", "R37", "B73", "R21", "G67"]` → `["G67", "B5", "G40", "R37", "B73", "R21"]`). The R cards (positions 3 and 5) are moved to positions 4 and 6, suggesting a shift to the right half.  

#### **Applicability**
- Rules are validated by the trajectory's steps (e.g., K1's rotation, K3's movement of R cards).  
- Unresolved cases (e.g., K2, K3 in SPLIT) require further evidence.  

#### **Evidence**
- Trajectory **H14** confirms K1 and K3 rules via observed state transitions.  
- Terminal reward (reward=1) validates that the goal was achieved using these rules.  

This skill provides actionable rules for K1 and K3, while highlighting gaps in knowledge for K2 and ambiguous cases.
