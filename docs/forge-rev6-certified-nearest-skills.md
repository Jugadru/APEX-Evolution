# FORGE REV6 — exact nearest and local adaptive refinement
2026-12-09. Original synthetic experiments, Python 3.13.5, Blender 5.3 RC f78a5e153839. 86 prior + 11 new directed tests, 97 distinct; prior three independent intersection oracles rerun without disagreement. All six reduction candidates rejected. No private code, assets or binaries published, no production promotion or model weight change.

## FORGE-21 — Busca racional conservadora de faces minimizadoras
Status: SCOPED
- Evidence: Coordenadas binárias finitas representadas em grade diádica inteira, distâncias quadráticas e baricêntricas racionais, projeção interior ou mínimo nos segmentos. Hierarquia AABB com poda estritamente acima da melhor distância. 11 testes, incluindo condição independente de projeção convexa, escalas 2^±400 e 50 comparações exaustivas. 25.350 consultas nativas em seis peles sintéticas, 258.760 avaliações de triângulo versus 113.939.800 oportunidades exaustivas; 99,773% menos avaliações.
- Limits: Não equivale a ganho de tempo de 440x, erro contínuo ou certificação da superfície antes de quantização. Rejeitar degenerações, usar IDs únicos e entradas finitas. Ângulos ainda calculados numericamente.
- Reuse: Usar limites inferiores exatos e podar somente estritamente acima do melhor valor; recuperar todos os minimizadores, validar pesos e condição convexa de otimalidade.

## FORGE-22 — Proveniência orientada e quantização das consultas
Status: SCOPED
- Evidence: Em 25.350 consultas das coordenadas efetivamente armazenadas, 4.145 empates exatos e 543 faces BVH fora dos conjuntos exatos minimizadores; diferença de distância <=5,9605e-8 m. 486 permutações verificadas, 210 mudanças de conjunto ao comparar query analítica e native. P95 pior normal geométrica igual nas três variantes A/E, 2,971637/2,178737 graus; pior normal suave .654390/.395460 graus.
- Limits: Identidade por tripla de coordenadas orientada, única nos fixtures; não prova ancestralidade semântica, nem invariância de pesos sob permutação dos cantos. Distância pequena não garante normal única. Não migrar critérios retrospectivamente.
- Reuse: Guardar bits da consulta e IDs de faces e ordem de cantos; separar conjuntos minimizadores exatos, próximos e correspondência semântica; usar baricêntricas para interpolação de normais e testar permutações.

## FORGE-23 — Refinamento local por normal e corda com borda protegida
Status: NEGATIVE_CONTROL
- Evidence: Seis variantes de coarsening/refinamento adaptativo com limiares locais 1,5°/.4mm, 2°/.7mm, 2,5°/1mm e faixa externa protegida. 6/6 passam 2mm e incidência paramétrica, 0/6 passam gates globais de normais. Cena conservadora 20.082 triângulos, 652 a menos, zero interseções inválidas detectadas em 169.944 pares candidatos; dois renders zebra, RMS .451898/1.510119 em escala 0–255.
- Limits: Sondagens locais não certificam erro contínuo; sem equivalência visual, espessura global, colisão geral ou aprovação artística. Não substitui a malha de referência.
- Reuse: Refinar onde erro local falha, preservar bordas e shape keys, mas medir normais geométricas e suaves globais e variação; preservar candidatos rejeitados e buscar otimização de triangulação com proveniência.

Retain all FORGE-14/17/20 negative/open records. Full historical native regressions, DV26/DV29, general continuous error and independent art remain open. No gate migration or merge.
