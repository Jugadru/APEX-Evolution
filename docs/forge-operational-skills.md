# FORGE — competências operacionais recuperadas (0.1.1–REV3)

Data: 2026-12-09. Catálogo de conhecimento técnico geral e resultados de fixtures sintéticos reportados pelo laboratório FORGE. A origem é o histórico 0.1.1, REV2 e REV3, consultado diretamente nos relatórios de checkpoint. A evidência completa permanece no ambiente privado autorizado; não reproduzir código, ativos, imagens, binários ou materiais privados aqui. Esta ação é catalogação documental, não uma nova execução dos experimentos. Python 3.13.5, Blender 5.3 RC; comparações CAD com CadQuery/OCCT, oráculos LP/GEOS/racional. Sem produção, sem pesos alterados.

SCOPED = evidência histórica limitada aos fixtures declarados; OPEN = gate não satisfeito. Nenhuma habilidade é universal. Os números são evidência histórica recuperada, não novos resultados. Não combinar amostras de experimentos diferentes como benchmarks cegos.

## FORGE-01 — Escultura e gaiolas editáveis

Status: SCOPED | Tags: sculpt, cage, shape-keys

- Evidência: Ensaios nativos confirmaram edição reversível, preservação do original e reabertura; três shape keys de escultura preservadas na revisão de uma superfície sintética.
- Limites e contraexemplos: Não equivale a anatomia humana, escultura geodésica ou transporte intrínseco de detalhes.
- Aplicação: Guardar gaiola e controles, medir regiões protegidas e validar edição após reabrir.

## FORGE-02 — Suavização com máscara estrita

Status: SCOPED | Tags: sculpt, fairing, mask

- Evidência: Compensação global de volume deslocou vértices fora da máscara em teste nativo; desligá-la no modo mascarado eliminou a regressão.
- Limites e contraexemplos: Não garante volume global no modo mascarado; não é G2.
- Aplicação: Validar vértices internos e externos à máscara; adicionar restrições explícitas se volume também for requisito.

## FORGE-03 — Orientação de dutos e paredes

Status: SCOPED | Tags: duct, normals, thickness

- Evidência: Um duto reto de raio externo 200 mm e parede 10 mm tinha envelope aproximado de 210,34 mm; orientação exterior corrigida manteve raio <=200,001 mm.
- Limites e contraexemplos: Mudança de fase angular exige migração de receitas; não certifica espessura mínima global.
- Aplicação: Verificar winding, radial, volume assinado e envelope antes de solidificar; medir folga e interseções separadamente.

## FORGE-04 — Reparo sem perda semântica

Status: SCOPED | Tags: repair, attributes, topology

- Evidência: Soldagem com atributos personalizados conflitantes foi reproduzida; rejeição explícita evita perda silenciosa no fixture.
- Limites e contraexemplos: Não resolve conflitos de atributos nem reparo universal.
- Aplicação: Definir política por atributo, preservar fonte e recusar operações ambíguas.

## FORGE-05 — Booleanas, cavidades e espessura reais

Status: SCOPED | Tags: boolean, cavity, cad

- Evidência: Carcaça sintética: volume analítico 0,2442 m³, CAD 0,2442 e malha Blender 0,244200005; 48 triângulos, fechamento e orientação aprovados.
- Limites e contraexemplos: Caso planar sem bevel; não certifica sólidos curvos, fabricação ou desempenho geral.
- Aplicação: Comparar volume, seção, paredes, abertura, fechamento e preservação do histórico CAD; não simular rebaixo por cor.

## FORGE-06 — Tesselação adaptativa para superfícies

Status: SCOPED | Tags: tessellation, surfaces, optimization

- Evidência: Em dois casos sintéticos, 2304→200 e 2304→660 quads, erros amostrados 1,771 e 1,851 mm sob limite 2 mm; grade uniforme mais precisa.
- Limites e contraexemplos: Redução de custo específica; sem limite contínuo global, equivalência visual ou LOD de produção.
- Aplicação: Congelar tolerância e referências; medir erro, normais, bordas e custo; manter alternativa uniforme.

## FORGE-07 — CAD refinado versus representação híbrida

Status: SCOPED | Tags: cad, tessellation, surfaces

- Evidência: CAD inicial 5,678/4,087 mm falhou limite 2 mm; refinado 1,097/0,630 mm passou. Híbrido 1,515/1,587 mm passou com 400/1320 triângulos versus 1427/59127 do CAD refinado.
- Limites e contraexemplos: Comparação bidirecional amostrada contra referência densa, não ranking universal; CAD refinado mais preciso.
- Aplicação: Comparar critérios iguais, preservar representação paramétrica e STEP; não tratar tolerância configurada como erro medido.

## FORGE-08 — Auditoria racional de interseção

Status: SCOPED | Tags: intersection, topology, qa

- Evidência: Auditoria de triângulos com aritmética racional, coplanares e adjacências: 14 testes dirigidos; concordância histórica em 1200 casos LP, 200 verificações GEOS de subconjunto e 294 casos racionais, incluindo 84 próximos de contato.
- Limites e contraexemplos: Entradas representadas e não degeneradas; não prova contenção, distância mínima, movimento ou universalidade. GEOS é subconjunto, não somar como casos distintos.
- Aplicação: Testar predicados por oráculos independentes, separar adjacência legítima, rejeitar entradas inválidas e orçamento excedido.

## FORGE-09 — Reconstrução de gaiola em vez de SubD indiscriminado

Status: SCOPED | Tags: sculpt, subdivision, silhouette

- Evidência: Desvio de superfície sintética original 8,070 mm; SubD 20,418 mm; 24/36/48 grades 3,790/2,555/1,192 mm. Apenas 48 atingiu 2 mm mantendo pico e controles.
- Limites e contraexemplos: Mais polígonos; resultado dependente da receita conhecida; não é recomendação universal de grade densa.
- Aplicação: Preservar landmarks, comparar contorno e normais com mesma referência, considerar adaptação de loops antes de densificar.

## FORGE-10 — Correspondência paramétrica e projeção

Status: SCOPED | Tags: retopology, projection, surfaces

- Evidência: Projeções nativas refinadas ficaram ~29,9 mm da referência de afastamento suave; correspondência estruturada 0,428 mm, bordas coincidentes e simetria preservada.
- Limites e contraexemplos: Mudança explícita de intenção/contrato em relação à projeção original; não offset constante ou retopologia genérica; requer regeneração ao mudar alvo.
- Aplicação: Definir correspondência e afastamento antes de escolher Shrinkwrap; arquivar receita anterior, validar bordas e alvo.

## FORGE-11 — Reflexos e variação das normais

Status: SCOPED | Tags: zebra, wireframe, curvature, vision

- Evidência: Diagnósticos zebra e wireframe comparáveis revelaram irregularidades mesmo com topologia aprovada. Variação RMS de normais suaves 1,1894→0,4141 e 1,2387→0,08894 em dois estudos.
- Limites e contraexemplos: Derivadas por parâmetro, não curvatura principal nem G2; não avaliação artística independente.
- Aplicação: Renderizar vistas idênticas antes/depois, separar normais suaves/geometria, medir desvio nos dois sentidos e inspecionar bordas.

## FORGE-12 — Diagnóstico numérico em precisão dupla

Status: SCOPED | Tags: numerics, normals, curvature

- Evidência: Diferenças finitas aninhadas em precisão simples produziram ângulo espúrio próximo de 180°; recomputar referência em dupla precisão corrigiu a medição.
- Limites e contraexemplos: Não garante estabilidade em qualquer escala ou chart singular.
- Aplicação: Verificar convergência e condicionamento; distinguir defeito da malha de defeito do instrumento.

## FORGE-13 — Provas de editabilidade e regressão

Status: SCOPED | Tags: qa, memory, blender

- Evidência: Histórico de 21 operadores exercitados, 50 testes dirigidos e 7 adicionais de reabertura. Auditoria de cena sintética revisada: 20734 triângulos visíveis, 0 interseções inválidas detectadas.
- Limites e contraexemplos: Não é homologação integral, execução nova ou prova de ausência de defeitos em produção; testes históricos de outros componentes e avaliação humana permanecem gates.
- Aplicação: Reabrir arquivo, editar controles, comparar baseline, validar atributos e referências; separar PASS local de CI e gates nativos.

## FORGE-14 — Certificação artística e G2 pendentes

Status: OPEN | Tags: curvature, seams, artistic-review

- Evidência: Provas analíticas de continuidade em memória Da Vinci e diagnósticos FORGE são complementares; inspeção visual independente e certificação de junções arbitrárias não demonstradas.
- Limites e contraexemplos: DV26/DV29 e FORGE integral permanecem abertos; sem aprovação Class-A.
- Aplicação: Consultar DV02, DV28, DV02-WORLD-T01 (PR #9); exigir referência calibrada, tensor em referencial físico, regularidade interior e revisão independente.

## Transferência para a próxima tarefa
Recuperar os cartões por tags no registro, selecionar apenas os pertinentes à geometria, conferir a fonte original no ambiente autorizado e critérios da tarefa, repetir experimentos em referência inédita quando possível. Preservar tentativas falhas, baseline e editabilidade. Não inferir G2 de zebra, robustez global de triângulos auditados, nem aptidão artística de contagem de polígonos. Recuperar também as extensões Da Vinci em PRs independentes, inclusive PR #9. Nenhum merge ou avanço de versão.
