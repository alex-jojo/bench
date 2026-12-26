---
name: state-prediction-q06-h14
description: |
  **Skill Output:**
---

**Skill Output:**  
The key presses affect the queue based on the color and positions of the target cards. For **K1 (G)**:  
- **BOTH_RIGHT**: Swap the first three cards (positions 1–3) left by two positions.  
  - Example: `["B5", "R37", "B73", "G67", "R21", "G40"]` → `["B73", "B5", "R37", "G67", "R21", "G40"]`.  

For **K3 (R)**:  
- **SPLIT**: Swap the red cards between the left and right halves.  
  - Example: `["R37", "B73", "B5", "G67", "R21", "G40"]` → `["G40", "R37", "B73", "B5", "G67", "R21"]`.  
- **BOTH_LEFT**: Move red cards to the right half, swapping with green cards in the right half.  
  - Example: `["R21", "G40", "R37", "B73", "B5", "G67"]` → `["G67", "B5", "G40", "R37", "B73", "R21"]`.  

**Observed Rules:**  
- K1 (G) in **BOTH_RIGHT** rotates the first three cards left by two.  
- K3 (R) in **SPLIT** swaps red cards between halves.  
- K3 (R) in **BOTH_LEFT** moves red cards to the right half, swapping with green cards.  

**Un-tested Cases:**  
- K1 (G) in **BOTH_LEFT** (e.g., green cards in positions 1–3).  
- K3 (R) in **BOTH_RIGHT** (e.g., red cards in positions 4–6).  

**Resolving Ambiguity:**  
The trajectory confirms K1 and K3 effects for specific cases but leaves other scenarios unverified. The goal is achieved by combining K1 (BOTH_RIGHT) and K3 (SPLIT/BOTH_LEFT) presses, aligning with the observed rules.
