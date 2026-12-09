# FORGE REV4 — curvature and coarsening operational evidence
2026-12-09. Transfer from controlled original synthetic experiments; Python 3.13.5, NumPy 2.3.5, Blender 5.3 RC. No private code, model, assets or binaries reproduced. No weight updates. Research only. 57/57 previous and 17/17 new directed tests, 67 native discovery plus 7 reopen; 1200 LP + 200 subset GEOS + 294 rational oracle comparisons without disagreements. Prior full Python CI passed, native historical suite remains incomplete. No production promotion.

## FORGE-15 — Tensor de curvatura em coordenadas físicas
Status: SCOPED
- Evidência: Experimentos sintéticos em Python/Blender: plano, esfera, cilindro, sela e reparametrização não linear de gráfico e cilindro; classificar G0/G1/G2 em pontos correspondentes usando QR do jacobiano, normal orientada e tensor completo. 17 testes novos de curvatura/receitas aprovados no conjunto.
- Limites: Não certificar toda a junção a partir de pontos amostrados; diferenças finitas requerem condicionamento e convergência; igualdade de autovalores não basta.
- Reuso: Recuperar DV02-WORLD-T01, comparar tensor em referencial físico; rejeitar charts singulares e verificar correspondência física. Usar oráculo analítico onde possível.

## FORGE-16 — Regularidade analítica de escultura compacta e offset radial
Status: SCOPED
- Evidência: Dois fixtures analíticos de suporte compacto: limites positivos da derivada horizontal/radial .625 e .8557225483; 2401 pontos por receita, verificações analíticas das curvaturas. No segundo, a coordenada radial física é monotônica e o gráfico radial tem derivadas primeira e segunda nulas no centro e no limite de suporte.
- Limites: Prova das receitas exatas específicas, não de malha, normal estimada numericamente, offset arbitrário, espessura global ou Class-A.
- Reuso: Provar regularidade/injetividade do mapa físico sob hipóteses conhecidas; analisar centros e bordas, não só interior; medir discrepância entre fórmula e implementação.

## FORGE-17 — Redução por curvatura e contraexemplo de QA de normais
Status: NEGATIVE_CONTROL
- Evidência: 37 candidatos de redução em dois estudos sintéticos; 33 cumpriram 2 mm amostrados, nenhum cumpriu todos os gates de normais anteriores. Coarsening de blocos exatamente planos preservou triângulos de altura não nula e normais de vértices compartilhados; 376 triângulos a menos na cena e zero interseções inválidas detectadas, mas métricas BVH p95/variação pioraram ligeiramente. Não promovido.
- Limites: Não prova equivalência visual, nem causa das diferenças de medição; hipótese de empate de vizinhança/precisão a confirmar. Não reduzir thresholds ou substituir gate antigo retrospectivamente.
- Reuso: Manter fonte e controles; comparar métodos locais conformantes em vez de só remover linhas inteiras; investigar empates de nearest-face com oráculo independente e validar antes de promover.

Preserve FORGE-14 OPEN, DV26/DV29, original thresholds and rejected candidates. No universal curvature/tessellation claim. Prior knowledge in FORGE-01–14 is not overwritten. New experiments were executed; this public documentation summarizes only generalizable technical evidence.
