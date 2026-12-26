

**Rule 1: Edit Operation by Relationship**
- For button K1 (AB):
  - If AB is direct: remove AB
  - If AB is indirect or disconnected: add AB
- For button K2 (CD):
  - If CD is direct: remove CD
  - If CD is indirect or disconnected: add CD
- For button K3 (BE):
  - If BE is direct: remove BE
  - If BE is indirect or disconnected: add BE

**Rule 2: Target Track Selection**
- The edit must target the inspection pair's track specified by the button (e.g., K1 → AB, K2 → CD, K3 → BE). Other tracks are unaffected.

**Rule 3: Relationship Classification**
- Direct: the inspection pair has a direct track (track exists between them)
- Indirect: no direct track, but connected through other stations
- Disconnected: no connection exists between the inspection pair

## Rule Table

### Button K1 (AB)
- If relationship is **disconnected** (AB not present): add AB
- If relationship is **direct** (AB present): remove AB

### Button K2 (CD)
- If relationship is **indirect** (C/D connected via others): remove CD
- If relationship is **disconnected** (CD not present and no path): add CD

### Button K3 (BE)
- If relationship is **disconnected** (BE not present): add BE
- If relationship is **direct** (BE present): remove BE
