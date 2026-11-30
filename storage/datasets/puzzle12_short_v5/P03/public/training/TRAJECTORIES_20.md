# P03 training histories

Buttons with the same glyph share a transition rule. Check the clicked cell's pre-click value and observe the full board after each click. Read each question's starting board, target and click budget from its initial_observation. Submit at the goal or exhaust the recorded budget for an automatic goal check.

Layout in row order: A[g2] B[g1] C[g2] D[g3] E[g3] F[g2] G[g3] H[g1] I[g1]

## H01

Start 010111011. Goal 011001001. Budget 7.

- 010111011 click E gives 010101011.
- 010101011 click G gives 010101111.
- 010101111 click I gives 010101110.
- 010101110 click C gives 011101110.
- 011101110 click H gives 011101101.
- 011101101 click G gives 011101001.
- 011101001 click D gives 011001001.

Terminal reward 1.

## H02

Start 001101000. Goal 001000011. Budget 7.

- 001101000 click G gives 001101100.
- 001101100 click B gives 011101100.
- 011101100 click I gives 011101101.
- 011101101 click C gives 000101101.
- 000101101 click D gives 000001101.
- 000001101 click B gives 010001101.
- 010001101 click I gives 010001100.

Terminal reward 0.

## H03

Start 100110001. Goal 010111101. Budget 8.

- 100110001 click B gives 110110001.
- 110110001 click D gives 110010001.
- 110010001 click F gives 110011001.
- 110011001 click E gives 110001001.
- 110001001 click D gives 110101001.
- 110101001 click G gives 110101101.
- 110101101 click E gives 110111101.
- 110111101 click A gives 010111101.

Terminal reward 1.

## H04

Start 000111111. Goal 001100001. Budget 6.

- 000111111 click A gives 100111111.
- 100111111 click B gives 110111111.
- 110111111 click B gives 101101111.
- 101101111 click A gives 001101111.
- 001101111 click E gives 001111111.
- 001111111 click H gives 001111100.

Terminal reward 0.

## H05

Start 101110100. Goal 000100010. Budget 7.

- 101110100 click G gives 101110000.
- 101110000 click D gives 101010000.
- 101010000 click F gives 101011000.
- 101011000 click D gives 101111000.
- 101111000 click A gives 001111000.
- 001111000 click F gives 000100000.
- 000100000 click H gives 000100010.

Terminal reward 1.

## H06

Start 011001110. Goal 001001000. Budget 6.

- 011001110 click F gives 010010110.
- 010010110 click E gives 010000110.
- 010000110 click I gives 010000111.
- 010000111 click A gives 110000111.
- 110000111 click F gives 110001111.
- 110001111 click I gives 110001110.

Terminal reward 0.

## H07

Start 110101110. Goal 001011100. Budget 8.

- 110101110 click H gives 110101101.
- 110101101 click H gives 110101111.
- 110101111 click B gives 101111111.
- 101111111 click H gives 101111100.
- 101111100 click E gives 101101100.
- 101101100 click D gives 101001100.
- 101001100 click E gives 101011100.
- 101011100 click A gives 001011100.

Terminal reward 1.

## H08

Start 000011100. Goal 010101101. Budget 5.

- 000011100 click E gives 000001100.
- 000001100 click B gives 010001100.
- 010001100 click B gives 001011100.
- 001011100 click E gives 001001100.
- 001001100 click H gives 001001110.

Terminal reward 0.

## H09

Start 110100110. Goal 100001010. Budget 5.

- 110100110 click H gives 110100101.
- 110100101 click D gives 110000101.
- 110000101 click C gives 111000101.
- 111000101 click G gives 111000001.
- 111000001 click D gives 111100001.

Terminal reward 0.

## H10

Start 111011000. Goal 111101011. Budget 8.

- 111011000 click I gives 111011001.
- 111011001 click C gives 100011001.
- 100011001 click D gives 100111001.
- 100111001 click A gives 000111001.
- 000111001 click H gives 000111011.
- 000111011 click B gives 010111011.
- 010111011 click F gives 011100011.
- 011100011 click H gives 011100000.

Terminal reward 0.

## H11

Start 100001001. Goal 011000001. Budget 4.

- 100001001 click E gives 100011001.
- 100011001 click B gives 110011001.
- 110011001 click B gives 101001001.
- 101001001 click C gives 110001001.

Terminal reward 0.

## H12

Start 000010101. Goal 010111100. Budget 6.

- 000010101 click A gives 100010101.
- 100010101 click I gives 100010100.
- 100010100 click B gives 110010100.
- 110010100 click A gives 010010100.
- 010010100 click D gives 010110100.
- 010110100 click F gives 010111100.

Terminal reward 1.

## H13

Start 101010010. Goal 011000110. Budget 6.

- 101010010 click D gives 101110010.
- 101110010 click E gives 101100010.
- 101100010 click G gives 101100110.
- 101100110 click B gives 111100110.
- 111100110 click D gives 111000110.
- 111000110 click A gives 011000110.

Terminal reward 1.

## H14

Start 110011001. Goal 010010000. Budget 5.

- 110011001 click F gives 111000001.
- 111000001 click A gives 011000001.
- 011000001 click I gives 011000000.
- 011000000 click B gives 000010000.
- 000010000 click B gives 010010000.

Terminal reward 1.

## H15

Start 110110101. Goal 000111101. Budget 5.

- 110110101 click A gives 010110101.
- 010110101 click E gives 010100101.
- 010100101 click F gives 010101101.
- 010101101 click C gives 011101101.
- 011101101 click B gives 000111101.

Terminal reward 1.

## H16

Start 000010110. Goal 001100010. Budget 4.

- 000010110 click C gives 001010110.
- 001010110 click G gives 001010010.
- 001010010 click E gives 001000010.
- 001000010 click D gives 001100010.

Terminal reward 1.

## H17

Start 101111101. Goal 011101100. Budget 7.

- 101111101 click C gives 110111101.
- 110111101 click E gives 110101101.
- 110101101 click G gives 110101001.
- 110101001 click D gives 110001001.
- 110001001 click F gives 111010001.
- 111010001 click B gives 100000001.
- 100000001 click F gives 100001001.

Terminal reward 0.

## H18

Start 111111011. Goal 011001000. Budget 4.

- 111111011 click D gives 111011011.
- 111011011 click G gives 111011111.
- 111011111 click H gives 111011100.
- 111011100 click C gives 100011100.

Terminal reward 0.

## H19

Start 001110010. Goal 101000001. Budget 4.

- 001110010 click E gives 001100010.
- 001100010 click A gives 101100010.
- 101100010 click D gives 101000010.
- 101000010 click H gives 101000001.

Terminal reward 1.

## H20

Start 011000110. Goal 011110001. Budget 8.

- 011000110 click B gives 000010110.
- 000010110 click H gives 000010101.
- 000010101 click G gives 000010001.
- 000010001 click D gives 000110001.
- 000110001 click B gives 010110001.
- 010110001 click G gives 010110101.
- 010110101 click I gives 010110100.
- 010110100 click A gives 110110100.

Terminal reward 0.
