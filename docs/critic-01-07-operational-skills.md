# Artistic Critic 0.1–0.7 — recuperação de competências operacionais

2026-12-09. Catálogo de evidências, não treinamento de pesos, plugin instalado ou homologação. Fontes: README.md e README_0.2.md–README_0.7.md do pacote local APEX_Artistic_Critic_0.7.zip, SHA-256 `07c6c403982a3e1676ac83a2d940ae1ffafd1b81bc622f1d611861dea6a98383`. 905/905 entradas SHA-256 conferidas; 92/92 testes Python reexecutados (14.325 s). T01 ZIP `c91abc6a879410739fb350a196e7f88fec0f9bfa5b4949eece494a97fc0f39d6`; 2/2 hashes congelados, 32/32 pontos e 16/16 transferências reexecutados, JSONs idênticos aos originais (ajuste exclusivo de caminho local no script de transferência). As demais matrizes e testes nativos são históricos, não novas execuções. Arquivos privados e modelos não publicados.

Recuperar a memória Da Vinci e as PRs de pesquisa complementares antes de modelar. Os registros abaixo complementam DV09, DV27, DV29, VISION-CRITIC e CRITIC-DETAIL-T01, sem duplicar seus IDs. Aplique apenas no domínio validado. Não confundir fixtures expostas com avaliação cega, PASS matemático com arte, ou diagnóstico com capacidade de correção.

## CRITIC-OPS-01 — Crítica regional baseada em evidências
- Estado: SCOPED.
- Tags: critique, qa, region.
- Evidência: 0.1: relatório com observação, evidência, hipótese de causa, gravidade, correção e reteste; 216 decisões de desafio, TP22/FP4/TN188/FN2.
- Limites: Fixtures relacionadas, causas hipotéticas, sem rótulos humanos; não é crítica autônoma de arte.
- Reutilização: Registrar região e evidência antes de avaliar; separar hipótese e fato; usar estados explícitos.

## CRITIC-OPS-02 — Resíduo de superfície multiescala
- Estado: SCOPED.
- Tags: surface, curvature, ripple.
- Evidência: 0.2: resíduo quadrático em 65/130/260 mm recuperou 2/2 ondulações históricas de 1,5 mm; desafio 10 TP, 2 FP, 0 FN.
- Limites: Vincos intencionais podem produzir alerta; cobertura e densidade importam; não é certificação G2.
- Reutilização: Combinar escalas físicas, cobertura e comparação direcional; preservar detector legado.

## CRITIC-OPS-03 — Referência semântica de linha de caráter
- Estado: SCOPED.
- Tags: crease, reference, curvature.
- Evidência: 0.3: 51 históricos (21 TP, 6 FP anteriores → 0 FP); 30 novos, 18 TP e 12 TN. Total 81/81 com contratos.
- Limites: Referências do mesmo gerador, intenção fornecida, não inferida.
- Reutilização: Comparar com alternativa autorizada; recalcular resíduos no próprio vinco, nunca mascarar região.

## CRITIC-OPS-04 — Cobertura e conectividade intrínseca
- Estado: NEGATIVE_CONTROL.
- Tags: geodesic, coverage, negative.
- Evidência: 0.3: G3 cobertura por área 10,63/65,87/87,93% em 65/130/260 mm; controle INCONCLUSIVE.
- Limites: Dijkstra por arestas, índice/conectividade compatíveis, <=6000 vértices; não é geodésica exata.
- Reutilização: Não aprovar baixa cobertura; recuperar DV30-RES, Heat/Steiner e testar distância máxima, RMS e barreiras.

## CRITIC-OPS-05 — Proteção regional complementar
- Estado: SCOPED.
- Tags: regression, region, sculpt.
- Evidência: 0.2: detectada ondulação colateral com máximo amostrado 1,148 mm; 0.3 detector semântico isolado perdeu deslocamento suave de 50 mm que guarda original rejeitou.
- Limites: Amostragem não prova máximo contínuo; não cobre todas as dependências.
- Reutilização: Combinar guardas de posição, forma, material e presença; preservar regiões não autorizadas.

## CRITIC-OPS-06 — Anatomia com contrato funcional
- Estado: SCOPED.
- Tags: anatomy, thickness, clearance.
- Evidência: 0.4: 48 candidatos, 42 TP/381 TN/9 abstenções previstas; sondas de parede, duto, lente, freio, contato convexo.
- Limites: Famílias relacionadas; parede aberta não mede espessura; raio de freio não certifica folga axial/dinâmica.
- Reutilização: Exigir função e interfaces registradas; separar superfície aberta intencional de parede sólida; medir folgas reais.

## CRITIC-OPS-07 — Folga intermediária contra plano
- Estado: SCOPED.
- Tags: collision, motion, oracle.
- Evidência: 0.4: 48/48 concordâncias com oráculo analítico restrito; exemplo extremos 14,650/69,650 mm, mínimo -0,704 mm.
- Limites: Rotação rígida contra semiespaço; não CCD geral. Três rótulos iniciais incorretos corrigidos com oráculo, não com limiar.
- Reutilização: Auditar intervalo e testemunho; testar extremos intermediários; preservar rótulos e casos iniciais.

## CRITIC-OPS-08 — Silhueta não convexa e inspeção regional
- Estado: SCOPED.
- Tags: silhouette, reference, region.
- Evidência: 0.5: preenchimento de concavidade IoU convexo 1, máscara ~.8192–.8223; para-lama G3 100 mm perdido globalmente, região IoU .571854.
- Limites: Projeção não recupera geometria oculta; referência exata é sintética.
- Reutilização: Comparar máscaras reais e vistas reservadas, regiões isoladas e profundidade; manter anatomia.

## CRITIC-OPS-09 — Calibração independente e incerteza
- Estado: SCOPED.
- Tags: camera, landmarks, uncertainty.
- Evidência: 0.5: 7/7 estados de calibração; RMS reservado .399 px com ruído, ~15 px incompatível; 30/30 exato, 24/30 com incerteza de 1 px.
- Limites: Seis controles válidos abstiveram; observações sintéticas; não física calibrada.
- Reutilização: Fixar câmera pela referência, nunca pelo candidato; separar treino/validação; propagar incerteza e abster.

## CRITIC-OPS-10 — Conformidade PBR e escala de textura
- Estado: SCOPED.
- Tags: material, pbr, texture.
- Evidência: 0.6: 34 candidatos, 22 defeitos/12 controles; escala do cupom corrigida sem alterar limites; 18 integrais BRDF simplificadas dentro de 1.01.
- Limites: Contratos explícitos; não modelos ópticos completos ou materiais físicos medidos.
- Reutilização: Separar parâmetros, escala física UV, cores lineares, canais, aparência e prova nativa; testar iluminação adversarial.

## CRITIC-OPS-11 — Importação não garante propriedades ópticas
- Estado: NEGATIVE_CONTROL.
- Tags: godot, optics, pbr, negative.
- Evidência: 0.6: 34/34 importações Blender/Godot; Godot 4/4 casos de verniz positivo e 4/4 de transmissão positiva perderam sinais esperados; editor reproduziu.
- Limites: Caminho de importação testado, não incapacidade do motor; equivalência óptica NOT_RUN.
- Reutilização: Bloquear promoção; verificar extensão glTF, adaptador/shader e render nativo sem aceitar perda silenciosa.

## CRITIC-OPS-12 — Descritores complementares de identidade
- Estado: SCOPED.
- Tags: identity, shape, normals.
- Evidência: 0.7: 70/96 primeira arquitetura (24 FP, 2 FN); combinação com normais e posição registrada 96/96 + 48/48 novos casos.
- Limites: Perfis sintéticos relacionados, sem classificação autônoma; escala absoluta e reflexão não garantidas.
- Reutilização: Comparar formas em frame registrado; usar distribuição de normais junto de D2/posição; proteger repetições funcionais.

## CRITIC-OPS-13 — Contagem não estabelece semântica de detalhes
- Estado: NEGATIVE_CONTROL.
- Tags: detail, identity, negative.
- Evidência: 0.7: 8/16 desafios adicionais corretos; oito remoções/deslocamentos não detectados. CRITIC-DETAIL-T01, PR #12: 32/32 e 16/16 transferência, reproduzidos nesta recuperação.
- Limites: Landmarks precisam de papéis e tolerâncias conhecidos; correspondência não prova função ou aparência.
- Reutilização: Usar CRITIC-DETAIL-T01 já indexado; preservar multiplicidade e validar forma, orientação e função separadamente.

## CRITIC-OPS-14 — Importação nativa e triangulação independente
- Estado: SCOPED.
- Tags: blender, godot, mesh, qa.
- Evidência: 0.7: 13/13 importações em cada motor com contagem igual a Python; G3 41.344 triângulos. 0.4: 49/49 Godot.
- Limites: Headless, não prova UV, aparência, orientação, física, performance ou preservação de materiais.
- Reutilização: Comparar buffers reais e atributos, não só status de importação; rerodar testes nativos quando pertinente.

## CRITIC-OPS-15 — Revisão humana e aparência artificial
- Estado: OPEN.
- Tags: human, art, identity, blind.
- Evidência: 0.7: painel anônimo de 16 pares, CSV vazio, gabarito separado; controles sintéticos ainda parecem brinquedos.
- Limites: Nenhum humano independente avaliou, ordem global não randomizada, sem corpus profissional.
- Reutilização: Recrutar avaliação independente, usar referências autorizadas, randomizar e registrar divergência; não promover por nota subjetiva.

## Procedimento operacional antes de modelar
1. Ler memória, guia e catálogo mais recentes, inclusive branches de pesquisa divergentes e regras do destino.
2. Fixar referência, escala, licença, papéis semânticos, fronteiras, regiões protegidas, critérios e vistas reservadas.
3. Escolher operadores pertinentes ao domínio; separar artista, crítico e QA. Preservar autorreferência como controle, nunca como prova externa.
4. Comparar alternativas com condições comuns, manter contraexemplos e medir região, global, geometria e aparência separadamente.
5. Validar arquivos avaliados/exportados, não só parâmetros. Rerodar gates aplicáveis, incluindo Blender/Godot quando pertinentes.
6. Registrar observação, causa hipotética, gravidade, correção, reteste, hash, versões, limites e regressões; abster quando faltarem evidências.

DV26, DV29, verniz/transmissão Godot, cobertura G3, percepção de artificialidade e homologação CRITIC permanecem abertos. Nenhuma versão 0.8 iniciada, nenhuma produção alterada. No merge.
