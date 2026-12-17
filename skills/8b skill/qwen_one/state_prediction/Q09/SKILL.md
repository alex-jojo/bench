

### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **Rules**  
For each key, the rearrangement depends on the **configuration** of its color cards (BOTH_LEFT, BOTH_RIGHT, SPLIT). The same rule applies consistently for the same key and case.  

- **K1 (Red)**  
  - **BOTH_LEFT**: Move both Red cards to the **right** half, preserving their order.  
  - **BOTH_RIGHT**: Move both Red cards to the **left** half, preserving their order.  
  - **SPLIT**: Move both Red cards to the **left** half, preserving their order.  

- **K2 (Blue)**  
  - **BOTH_LEFT**: Move both Blue cards to the **right** half, preserving their order.  
  - **BOTH_RIGHT**: Move both Blue cards to the **left** half, preserving their order.  
  - **SPLIT**: Move both Blue cards to the **right** half, preserving their order.  

- **K3 (Green)**  
  - **BOTH_LEFT**: Move both Green cards to the **right** half, preserving their order.  
  - **BOTH_RIGHT**: Move both Green cards to the **left** half, preserving their order.  
  - **SPLIT**: Move both Green cards to the **right** half, preserving their order.  

#### **Applicability**  
- **BOTH_LEFT**: Both cards of the color are in positions 1–3.  
- **BOTH_RIGHT**: Both cards of the color are in positions 4–6.  
- **SPLIT**: One card is in positions 1–3, the other in 4–6.  

#### **Unresolved Cases**  
- **K3 in H05**: Pressing K3 (Green) on a split configuration (positions 1 and 3) resulted in the Green cards moving to positions 2 and 4 (still split). This contradicts the hypothesis, but may be due to additional interactions or exceptions. Further analysis is needed.  

#### **Citations**  
- **H01**: K1 (Red) split → moved to left.  
- **H02**: K2 (Blue) split → moved to right.  
- **H03**: K1 (Red) both right → moved to left.  
- **H04**: K3 (Green) split → moved to right.  
- **H05**: K3 (Green) split → ambiguous movement.  
- **H07**: K2 (Blue) split → moved to right.  

This skill provides a reusable framework for predicting the effect of key presses based on the initial configuration of the color cards.