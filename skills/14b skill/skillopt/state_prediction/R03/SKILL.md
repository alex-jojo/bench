

## Button Action Rules

### K1 (AB)
- **direct**: remove AB
- **indirect**: remove AD if present, else add AC
- **disconnected**: add AB

### K2 (CD)
- **direct**: remove CD
- **indirect**: add CD
- **disconnected**: add CD

### K3 (BE)
- **direct**: remove BE
- **indirect**: toggle DE (add if absent, remove if present)
- **disconnected**: add BE

**State Transition Logic**:
- The relationship (direct/indirect/disconnected) is determined by connectivity between the inspection pair (AB, CD, BE) before the button press.
- The target track for modification is inferred based on the button's inspection pair and the relationship, as defined above.
