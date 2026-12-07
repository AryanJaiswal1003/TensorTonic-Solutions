## **Vector Projection**


![null](https://lh3.googleusercontent.com/rd-gg-dl/AHiVA1lNNC2GuciFh8qSNd0fG-ijXDRve26W9FtH_kn_XkzHHLTo3N_Qlm0zAEO3QW7DNMq_2i1nYd5fITlQwh-R4-dX3ucZdQoUvEDIRuMT3XZGSHqSWr1Iteuc7ZxKFS_s6YtDDBv7CVLCGbJu_LQYpiIWNEm1-JpyYDeaFWr2Zq7ufKpVd1qlLT9bbg3H4p1ChQm58GdUECSnjUdIOpqi775tTyjJdqTpBsMu0oK7FfZBfYX5NEmBEaUiOM-sf0O2mmtcdN2_jqutqCTLJfK5Aznh4H9bSCJs8h5s7FwRkPfSlJndXzQ2ipyJyzomurHAKbAr-tMqEMQTCwPlMCUISEiHmxyxduLaO6fpTciEWsLaVZeq7NFBE7HnVvOu5NtRtG23KX6cFMNeTuTQ71V-L7KypFw-kb7-9gW41w7_iYITKQRs_ARrrAwccbZk3Z6jyc9FNd9DgcPjiLM4B1cxgvTKyh4NrjMFSVl0CV-WuPupXbARqt5a2kJAamh68tp2rD39WFvUhBVS7Ob9tgp4RdOzcOABWc9cM4L5xwJQ7ohoZLTU5Ezv2SlcN6Z-MzioqmAw-xkI9fm7b7-KOsPJ1x74Rzk2IbB6B-EngOik0X5Xa9F5BLwEr7S-VLW-9Iahrt4ziEXy--cPBwA-c8ChqfTs6BgYlGlsGqEKWkGevDdiRryv9eipVqVexyOw6Mq6Ln05Wq4YdRqRXrYZobN7egJx1eUDt9A9WDtKh9-82zr5d0GeKDpggQ2BGg-f22Xxyzt_ehYMWYUnTMbRhAt9qumNJTWxEjn2dLfvzqzhz0K-Vo0Ld1BPOk4-H9k1gnpYfOvX7NDA9t7OHLStCTv79h2dTBxkfe5yOAIjYXe3z5DKgYrzqZEtL30928LinKJJpnfTsVTEIJo_U-HovI9cb8v8qb3kzdlLkMvLvFOw5yriwH-7LHnVu-dRsowHgDNYYOAzj78N9YVgeOf7UAmjM0TFhtPeYvrSxpMtUfKFxo7N0MPcND8A1MxEUCZRO3VQeesUFqkwOoGCqVdlqbbL6eImmnlCddB4hILOQgJe9HEQK2a3mggBVxJ20pHrsGejyVGNOhNKumtOPP6BK5PCRCBbIxIMYdz21J9Nv-NFIAe3A5cUfoEloMF2x6q7qQNe2hRHVZLOiZMpWjHd2-C0LAPmmlegoTVHHWYbvd6Nr_zfhKB7fmV9GUmNsMT4O8qfgfoF4KWzxKaVEJCigRuZ9GDgcRBjV_rKLyikPROVDbBgwzw6s5E-BnM9bvuNtoeVjypDDf0D7GWK6XAhPBXVfw2CkwhBde0FJUAW9yrMOA7kH3MzukYpP9LIkYFrdE03r8NQ2msxTR30Sz1rNMghecXjAF3NZoITtK5-4E6Hxo95IuqFBhKDN80LA_WliMi6exHKb97GvN2d3W0ZfKnL6YNljMiNQnMgNkf61bXCmZn9_ptSE-eQwRbi5ysVjg=s1200-rw)


**The diagram above illustrates the same geometric split in 2D:** 



A vector is broken into a piece lying parallel along the target direction (blue) and a piece perpendicular to it (red). In your function, `u` is the vector being projected (`project_vec`) and `v` defines the direction line (`dir_vec`).

- **Formula:** For vector $u$ projected onto non-zero vector $v$:

$$\text{proj}_v(u) = \frac{u \cdot v}{v \cdot v} v$$
- **Why **$v \cdot v$** in the Denominator?** Since $v \cdot v = \Vert{}v\Vert{}^2$, dividing by `np.dot(dir_vec, dir_vec)` gives the exact projection onto the unit direction vector $\hat{v} = v / \Vert{}v\Vert{}$ without taking a square root (`np.linalg.norm`).



- **Orthogonal Rejection:** Once you have `proj = vector_projection(u, v)`, the perpendicular component ("rejection") is simply `rejection = u - proj`, which satisfies `np.dot(rejection, v) == 0` (up to floating-point tolerance).



- **Edge Case to Watch:** If `v` is the zero vector (`[0, 0, ...]`), `np.dot(dir_vec, dir_vec)` is `0.0`, causing division by zero (`nan` or `inf` in NumPy).