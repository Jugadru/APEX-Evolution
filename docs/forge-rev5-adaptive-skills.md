# FORGE REV5 — nearest face and conforming adaptive tessellation
2026-12-09. Original synthetic controlled experiments. Python scientific NumPy 2.3.5, Blender 5.3 RC f78a5e153839. 74 previous +12 new directed tests, 86 distinct total; prior 1200 LP and 200 GEOS subset, 294 rational comparisons without disagreement. No source code, private assets, binary files, model weights or production changes. All reduction candidates rejected; historical full native regression and art still open.

## FORGE-18 — Oráculo de vizinhança com múltiplas faces
Status: SCOPED
- Evidence: Experimento Blender 5.3 RC, 4225 consultas por superfície, quatro malhas sintéticas. Inverter a ordem dos triângulos sem alterar geometria mudou 45/74 faces retornadas em duas referências e 32/34 erros angulares; distância independente concordou até 5.9605e-8 m. Consulta exaustiva binary64 com projeção interior e segmentos, conjunto de minimizadores aproximados a 1e-12 m; P95 pior normal igual antes/depois de simplificar regiões planas, 2.945652/2.111403 graus.
- Limits: Não demonstra empate exato em todos os casos, nem causalidade universal; arredondamento de entrada e degenerações podem alterar o resultado. Sem limite intervalar; não substitui gate histórico.
- Reuse: Testar permutação de faces, preservar conjunto de minimizadores e proveniência; separar distância, normal geométrica e normal interpolada. Acelerar com enumeração conservadora e certificar empates antes de migração de gate.

## FORGE-19 — Quadtree com estações de fronteira compartilhadas
Status: SCOPED
- Evidence: Partição de grade inteira 48x48, nove raízes 16x16, estações unitárias preservadas em toda borda de folha, triangulação com área assinada inteira e incidência dirigida; dez candidatos corrigidos passaram 2 mm amostrados e 192 bordas externas. Cena conservadora 20118 triângulos, 171372 pares auditados, zero interseções inválidas.
- Limits: Domínio e construção específicos; não prova injetividade global de superfícies arbitrárias nem qualidade visual. Todos os dez candidatos falharam algum gate anterior de normal; não promovidos.
- Reuse: Usar tesselação conformante, copiar posições de controles retidos, auditar área/incidência e geometria nativa; testar atributos, paredes, interfaces e normais independentemente.

## FORGE-20 — Estimativa sobre gaiola não deformada e redução por curvatura
Status: NEGATIVE_CONTROL
- Evidence: Primeira avaliação de normais na gaiola-base ignorava shape keys, aceitou blocos enormes e falhou distância 8/10. Corrigir para malha nativa avaliada recuperou 10/10 no gate de 2 mm; 0/10 passam todos os gates. Variante mais agressiva reduziu peles em 24.48/29.17%, com piora normal. Render conservador mostrou alteração na borda; RMS 2.896877/255.
- Limits: Curvatura por diferença de normais amostradas é heurística, não limite de erro contínuo. Não é equivalência artística nem autorização de redução.
- Reuse: Calcular métrica na mistura realmente avaliada, preservar o negativo original e validar normais, fronteiras, reflexos e espessura antes de promover. Manter gates e baseline.

The exhaustive additional quadtree nearest audit timed out after the first surface; not a complete success. Preserve FORGE-14, DV26/DV29, original metrics, and all negative controls. No gate migration or merge.
