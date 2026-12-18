

# Valve Delta Rules for Tank Level Adjustments (TK03)

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).  
2. **Compare the connected tanks** to determine the comparison case:  
   - **HIGH**: Left tank level > Right tank level  
   - **EQUAL**: Left tank level = Right tank level  
   - **LOW**: Left tank level < Right tank level  
3. **Apply the delta vector** for the valve and comparison case (see rules below).  
4. **Update all four tanks** simultaneously using:  
   `next_state[i] = max(0, before[i] + delta[i])`  

---

## Supported Rules

### **Valve V1 (A & B)**
| Comparison Case | Delta Vector        | Example (before → after) |
|----------------|---------------------|--------------------------|
| **HIGH (A > B)** | `[+1, 0, 0, 0]`     | `[7,5,10,6]` → `[8,5,10,6]` (H03) |
| **EQUAL (A = B)** | `[1, -1, -1, 0]`    | `[7,7,5,6]` → `[8,6,4,6]` (H09) |
| **LOW (A < B)** | `[0, +1, 0, -1]`    | `[5,9,10,8]` → `[5,10,10,7]` (H01) |

---

### **Valve V2 (B & C)**
| Comparison Case | Delta Vector        | Example (before → after) |
|----------------|---------------------|--------------------------|
| **HIGH (B > C)** | `[0, 0, +1, 0]`     | `[8,8,7,7]` → `[8,8,8,7]` (H04) |
| **EQUAL (B = C)** | `[-1, 0, -1, 0]`    | `[8,8,8,7]` → `[7,8,7,7]` (H01) |
| **LOW (B < C)** | `[0, -1, +1, 0]`    | `[6,5,9,6]` → `[6,4,10,6]` (H02) |

---

### **Valve V3 (C & D)**
| Comparison Case | Delta Vector        | Example (before → after) |
|----------------|---------------------|--------------------------|
| **HIGH (C > D)** | `[0, 0, -1, 0]`     | `[10,7,7,3]` → `[10,7,6,3]` (H01) |
| **EQUAL (C = D)** | `[-1, 0, -1, 0]`    | `[7,5,7,7]` → `[6,5,6,7]` (H01) |
| **LOW (C < D)** | `[-1, +1, +1, 0]`   | `[6,5,6,8]` → `[5,6,7,8]` (H01) |

---

## Unresolved Cases

- **V1 LOW (A < B)**: Conflicting deltas observed (e.g., `[0, +1, 0, -1]` vs `[0, +1, 0, 0]`).  
- **V2 HIGH (B > C)**: Inconsistent deltas (e.g., `[0, 0, +1, 0]` vs `[0, 0, 0, +1]`).  
- **V3 LOW (C < D)**: Conflicting deltas (e.g., `[-1, +1, +1, 0]` vs `[0, 0, +1, 0]`).  
- **V2 EQUAL (B = C)**: One source (`H16`) suggests `[-1, 0, -1, +1]`, conflicting with others.  
- **V3 HIGH (C > D)**: Some sources suggest `[0, 0, -1, 0]`, while others imply additional effects.  

---

## Key Constraints

- **Delta vectors apply to all four tanks** simultaneously, even if unrelated to the valve's direct connections.  
- **Negative levels are clamped to zero** (e.g., `max(0, before[i] + delta[i])`).  
- **Rules are consistent with observed examples** but cannot generalize to untested scenarios.  

---

## Notes

- **Trajectory H01** confirms V1 LOW, V2 EQUAL, and V3 HIGH deltas.  
- **Trajectory H03** validates V1 HIGH and V2 LOW deltas.  
- **Trajectory H09** confirms V1 EQUAL and V3 EQUAL deltas.  
- **Unresolved cases** (e.g., V2 HIGH) may behave differently in unobserved scenarios.  

This skill applies only to the observed cases in the provided trajectories. For untested comparisons, predictions require further validation.