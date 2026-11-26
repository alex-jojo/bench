# P12 training histories

Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Observe the full board after each click. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g1] C[g3] D[g2] E[g2] F[g1] G[g3] H[g3] I[g1]

## H01

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click E gives 100000011.
- 100000011 click B gives 110000011.
- 110000011 click G gives 110000111.
- 110000111 click H gives 110000101.

Terminal reward 1.

## H02

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click H gives 110110001.
- 110110001 click G gives 110110101.
- 110110101 click E gives 100000101.
- 100000101 click B gives 110000101.

Terminal reward 1.

## H03

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click E gives 100000011.
- 100000011 click F gives 100001010.
- 100001010 click B gives 110001010.
- 110001010 click G gives 110001110.
- 110001110 click H gives 110001100.
- 110001100 click F gives 110000101.

Terminal reward 1.

## H04

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click H gives 110110001.
- 110110001 click B gives 101110001.
- 101110001 click E gives 101000001.
- 101000001 click A gives 001000001.
- 001000001 click G gives 001000101.
- 001000101 click B gives 010000101.
- 010000101 click A gives 110000101.

Terminal reward 1.

## H05

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click E gives 100000011.
- 100000011 click A gives 000000011.
- 000000011 click H gives 000000001.
- 000000001 click B gives 010000001.
- 010000001 click I gives 010000000.
- 010000000 click G gives 010000100.
- 010000100 click I gives 010000101.
- 010000101 click A gives 110000101.

Terminal reward 1.

## H06

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click H gives 110110001.
- 110110001 click E gives 100000001.
- 100000001 click G gives 100000101.
- 100000101 click B gives 110000101.

Terminal reward 1.

## H07

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click E gives 100000011.
- 100000011 click H gives 100000001.
- 100000001 click G gives 100000101.
- 100000101 click B gives 110000101.

Terminal reward 1.

## H08

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click E gives 100000011.
- 100000011 click A gives 000000011.
- 000000011 click H gives 000000001.
- 000000001 click B gives 010000001.
- 010000001 click G gives 010000101.
- 010000101 click A gives 110000101.

Terminal reward 1.

## H09

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click E gives 100000011.
- 100000011 click A gives 000000011.
- 000000011 click G gives 000000111.
- 000000111 click B gives 010000111.
- 010000111 click H gives 010000101.
- 010000101 click A gives 110000101.

Terminal reward 1.

## H10

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click E gives 100000011.
- 100000011 click B gives 110000011.
- 110000011 click F gives 110001010.
- 110001010 click B gives 101011010.
- 101011010 click H gives 101011000.
- 101011000 click G gives 101011100.
- 101011100 click B gives 110001100.
- 110001100 click F gives 110000101.

Terminal reward 1.

## H11

Start 110110011. Goal 110000101. Budget 4.

- 110110011 click H gives 110110001.
- 110110001 click E gives 100000001.
- 100000001 click H gives 100000011.
- 100000011 click C gives 101000011.

Terminal reward 0.

## H12

Start 110110011. Goal 110000101. Budget 5.

- 110110011 click E gives 100000011.
- 100000011 click I gives 100000010.
- 100000010 click D gives 100100010.
- 100100010 click A gives 000100010.
- 000100010 click H gives 000100000.

Terminal reward 0.

## H13

Start 110110011. Goal 110000101. Budget 6.

- 110110011 click H gives 110110001.
- 110110001 click A gives 010110001.
- 010110001 click B gives 001110001.
- 001110001 click E gives 001000001.
- 001000001 click B gives 010000001.
- 010000001 click G gives 010000101.

Terminal reward 0.

## H14

Start 110110011. Goal 110000101. Budget 7.

- 110110011 click E gives 100000011.
- 100000011 click I gives 100000010.
- 100000010 click C gives 101000010.
- 101000010 click G gives 101000110.
- 101000110 click D gives 101100110.
- 101100110 click G gives 101100010.
- 101100010 click A gives 001100010.

Terminal reward 0.

## H15

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click H gives 110110001.
- 110110001 click C gives 111110001.
- 111110001 click E gives 101000001.
- 101000001 click H gives 101000011.
- 101000011 click G gives 101000111.
- 101000111 click E gives 111110111.
- 111110111 click B gives 101110111.
- 101110111 click C gives 100110111.

Terminal reward 0.

## H16

Start 110110011. Goal 110000101. Budget 4.

- 110110011 click E gives 100000011.
- 100000011 click I gives 100000010.
- 100000010 click F gives 100001010.
- 100001010 click A gives 000001010.

Terminal reward 0.

## H17

Start 110110011. Goal 110000101. Budget 5.

- 110110011 click E gives 100000011.
- 100000011 click B gives 110000011.
- 110000011 click G gives 110000111.
- 110000111 click C gives 111000111.
- 111000111 click H gives 111000101.

Terminal reward 0.

## H18

Start 110110011. Goal 110000101. Budget 6.

- 110110011 click E gives 100000011.
- 100000011 click H gives 100000001.
- 100000001 click A gives 000000001.
- 000000001 click C gives 001000001.
- 001000001 click F gives 001001000.
- 001001000 click C gives 000001000.

Terminal reward 0.

## H19

Start 110110011. Goal 110000101. Budget 7.

- 110110011 click E gives 100000011.
- 100000011 click F gives 100001010.
- 100001010 click B gives 110001010.
- 110001010 click C gives 111001010.
- 111001010 click G gives 111001110.
- 111001110 click H gives 111001100.
- 111001100 click F gives 111000101.

Terminal reward 0.

## H20

Start 110110011. Goal 110000101. Budget 8.

- 110110011 click E gives 100000011.
- 100000011 click F gives 100001010.
- 100001010 click G gives 100001110.
- 100001110 click A gives 000001110.
- 000001110 click C gives 001001110.
- 001001110 click F gives 001000111.
- 001000111 click B gives 010000111.
- 010000111 click I gives 010000110.

Terminal reward 0.
