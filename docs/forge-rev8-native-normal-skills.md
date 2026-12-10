# FORGE REV8 — native normal optimization
2026-12-10. Original synthetic experiments, Python 3.13.5, Blender 5.3 RC f78a5e153839, Godot 4.7.2. 109 prior + 8 new directed tests, 117 distinct. Three historical intersection oracles rerun, no disagreement. No private code, geometry or binaries published. All 34 experimental variants rejected; keep REV3 authoring source.

## FORGE-28 — Integração de resíduos de normais nativas com travas
Status: SCOPED
- Evidence: Duas peles sintéticas com normais Blender avaliadas. Resíduo de inclinação de gráfico integrado por Jacobi amortecido, correção vertical limitada e reversível. 673 vértices protegidos por superfície; 9184/6855 coordenadas antigas de chaves verificadas, toggle exato. P95 suave E .427682→.344839 graus, variação .105356→.097241. A P95 suave .638655→.622380. 8 testes novos; 117 dirigidos acumulados.
- Limits: Requer gráfico regular nz>.1, não solver exato ou normais contínuas. E geométrico piora, ambas as variantes não passam todos os gates. Limite proposta .125mm, leitura nativa até .125005841mm, guard .126mm. Não extrapolar para superfícies arbitrárias.
- Reuse: Extrair normais realmente avaliadas, propor diferenças verticais via resíduo de inclinação, impor travas e chave reversível; selecionar por métricas reais do motor e não apenas proxy.

## FORGE-29 — Métrica anisotrópica de diagonais e controle negativo
Status: NEGATIVE_CONTROL
- Evidence: Tensor de curvatura físico orienta métrica ||S e||² + .5²||e||²; 23/30 trocas convexas adicionais sem mover vértices. A pior razão normalizada 1.011744→1.005696 isoladamente, E 1.184540→1.257034 (piora). 34 variantes, 34 passam distância amostrada 2mm, 0 todos os gates; preservar ambos os resultados.
- Limits: Métrica local de diagonal, não remeshing completo ou alinhamento global, nem garantia de redução de erro angular; seleção adaptativa não blind.
- Reuse: Compare conectividade original e alternativa anisotrópica, mantenha orientação e interfaces, avalie os resultados nativos antes de aceitar; não assumir ganho pela curvatura.

## FORGE-30 — Minimax nativo, sondagem deslocada e recertificação
Status: SCOPED
- Evidence: Minimax das três razões de erros legados: A 1.011744→1.000992, E 1.184540→1.093306, ambos FAIL. Grade deslocada pós-seleção 24576 sondagens em seis malhas, A melhora três métricas frente à referência, E só suave. Provas contínuas ideais anteriores reproduzidas em todos os campos não temporais; selecionados 40400 subtriângulos, zero inconclusivos, limites 1.994234/1.988961mm. PL correspondente <=.453235mm. 169590 pares de interseção, zero inválidos, 2/2 importações estáticas em cada motor.
- Limits: Grade nova do mesmo fixture, não validação independente de família nem substituto dos gates antigos. Certificado ideal de posição não G2, E normal ideal distinta da fórmula numérica. Minimax não aprovação; pode preferir duas falhas pequenas a uma. Sem equivalência artística.
- Reuse: Separar score de ranking da decisão de aceitação; manter negativos e grades originais, congelar antes de sondagens alternativas, repetir prova contínua e auditoria nativa após correções.

Preserve earlier FORGE negative controls, exact-nearest tests, continuous certificate scope, all legacy gates, DV26/DV29, historical full native and independent art. No merge or weight update.
