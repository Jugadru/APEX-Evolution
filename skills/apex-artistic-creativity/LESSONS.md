# Memória artística e geométrica — C1 a C6

Os resultados abaixo são registros históricos dos laboratórios, não novos ensaios nativos deste commit. Consulte o checkpoint original para reproduzir.

| ID | Lição confirmada no caso / falha | Limite e regra |
|---|---|---|
| C1 | Silhuetas ortográficas não reconheciam rotação arbitrária; composições de tubos e costuras podiam intersectar. | Usar descritor invariante e teste de malha; preservar originais. C1 foi reconstruída por código em C2, não identidade byte a byte dos OBJ originais. |
| C2 | SDF suave reduziu ângulo máximo adjacente 81,60° → 15,29°. Coons tinha salto de normais 43,94°, Hermite corrigiu no caso. BVH não detectou controle coplanar. | Suavização altera volume; SAT independente; G1 não implica Class-A. |
| C3 | Voronoi e gyroid originais instáveis em resoluções sucessivas. Redesenhos esférico e fase sólida estáveis nos níveis testados. Amostragem adaptativa reduziu avaliações em 75,07% sem alterar malha no caso. | Redesenhos não equivalem às formas originais; Marching Cubes final ainda denso. Fronteiras antigas incompatíveis não admitem G1/G2 regular integral sem alteração. |
| C3-G2 | Rede compatível Hermite quíntica preservou oito fronteiras e igualou derivadas até segunda ordem simbolicamente. | Caso construído; não solução geral. |
| C4 | Dual Contouring adaptativo QEF podia produzir contatos apesar da topologia válida. Mistura QEF e centro corrigiu Bastion/Estuary nos testes. | Não certifica Manifold DC geral. Bevel celular gerou 256 contatos por variante; anéis explícitos mantiveram Euler -34 e zero contatos em três níveis. |
| C4-Gregory | Gregory bicúbico tinha salto de curvatura 0,880405; híbrido Gregory-Hermite corrigiu interior da costura preservando quatro fronteiras. | Extremos racionais não certificados, não Gregory biquíntico puro. |
| C5 | 18 auditorias históricas pendentes concluídas, 19 revisões de faces diminutas (182 → 0), maior distância amostrada 2,792e-5. | Originais preservados; instabilidade entre resoluções antigas continua. |
| C5-Multires | Oriflamme R0 apresentou 181 contatos invisíveis no clay; reduzir intensidade do pincel corrigiu R1. | Perdeu expressividade; investigar pincel com restrições. |
| C5-DC | Octree esparsa e vários vértices por célula preservaram duas componentes em controles diagonais. Contração com condição de link reduziu vértices. | Não é emissão recursiva integral do Manifold DC publicado. |
| C5-Faultline | Priorizar vinco reduziu erro local 19,24%, aumentou erro global 12,68%. | Otimização multiobjetivo, não generalizar. |
| C6-grammar | Derivações por papéis: três curvas contraponto e quatro divergentes. Loom regenerado byte a byte. | Divergente só sketch; rótulos não reconhecimento de subformas; Blender AUTO Bézier é visualização, não spline SciPy exata. |
| C6-art | Acanthus (osso/folha), Tectonic (arquitetura), Loom (tecelagem), Escapement (mecânica). 22 variantes, quatro conceitos. | Acanthus ainda arredondada; Tectonic lembra extrusão; Loom sem suporte físico; Escapement não mecanismo funcional. Não confundir geometria distinta com originalidade. |
| C6-detector | 182 históricos, 16.471 pares internos, 4.004 novos × antigos. 30 controles do descritor max 1,806823e-14. | Só três vizinhos por conceito alinhados; BVH resíduo max 4,396075e-5, pior que C4 1,07308e-6. KD-tree float64 max 4,898068e-14 apenas para mesma tesselação. |
| C6-aniso | 2.048 triângulos: RMS uniforme 0,000437234, ponderado 0,000087486; p95/p5 arestas 2,018 → 6,510. | Superfície extrudada conhecida, não remalhador geral. |
| C6-DC | Dois níveis de contração preservaram topologia em seis variantes; tetraedro rejeitou seis contrações. | Nível grosseiro perde volume e aumenta RMS (toro 0,00320462 → 0,01383325). Não promover só por reduzir vértices. |
| C6-G2 | Reparametrização não linear: G2 sem C2, 201 amostras, salto de curvatura 8,88e-16. | Caso polinomial compatível, não reprodução Gregory racional publicado. |

## Bloqueios a manter abertos
Manifold Dual Contouring integral com emissão recursiva; Gregory biquíntico publicado integral; redes arbitrárias G2 e cantos incompatíveis; remalhamento anisotrópico genérico; alinhamento entre tesselações e simetrias com precisão melhor que BVH C6; Class-A; crítica humana independente; contenção e interseções entre faces adjacentes. Não alegar que esses itens estão resolvidos.

## Próximo estudo C7
Priorizar observação de anatomia, composição complexa e reconhecimento de subformas; reconstrução fiel de peças isoladas em trilha separada; melhorar alinhamento e remalhamento; preservar acervo, falhas, critérios. Não iniciar automaticamente nem modificar produção.

## Atualização C7
Consulte [CREATIVITY_7.md](CREATIVITY_7.md) para as novas lições, evidências e bloqueios. Este arquivo mantém o histórico C1–C6.

## Atualização C8
Consulte [CREATIVITY_8.md](CREATIVITY_8.md) para os experimentos de escultura restrita, perspectiva, reconhecimento de subcurvas, retopologia e bloqueios.

## Atualização C9
Consulte [CREATIVITY_9.md](CREATIVITY_9.md) para os experimentos de observação anatômica, ARAP, reconstrução não convexa, retopologia e bloqueios.

## Atualização C10
Consulte [CREATIVITY_10.md](CREATIVITY_10.md). O gatilho de cancelamento do QuadriFlow em Carapace foi reproduzido: tolerância absoluta de arestas curtas; escalar coordenadas temporariamente antes da operação e restaurar escala depois. Não alterar tolerâncias, reauditar saída e medir desvio. O documento também registra os limites das novas técnicas.

## Atualização C11
Consulte [CREATIVITY_11.md](CREATIVITY_11.md). O replay QuadriFlow de Carapace é idêntico byte a byte. O detector temporal bloqueia resultados indeterminados; a emissão dual recursiva e a mistura racional de jatos avançaram em casos específicos, sem garantia geral. Não confundir gates experimentais com homologação.

## Atualização C12
Consulte [CREATIVITY_12.md](CREATIVITY_12.md). Testes de adjacências lineares, detecção de marcadores em PNG sintéticos, retopologia com orçamento igual, arquitetura Stator e fairness intrínseca. Conservar falhas e limites; igualdade deve comparar métricas exatas, não resumos arredondados.

## Atualização C13
Consulte [CREATIVITY_13.md](CREATIVITY_13.md). Certificados de separação e deformação em aritmética inteira/racional nos controles, critério topológico MDC direto, correspondência SIFT sem IDs sintéticos e proteção de arestas de característica. Preservar outliers, falhas de qualidade e limitações; não declarar homologação geral.

## Atualização C14
Consulte [CREATIVITY_14.md](CREATIVITY_14.md). Integração recursiva MDC com critérios topológicos; avaliador da representação Gregory de 52 controles; certificados diádicos com área mínima histórica; reconstrução real parcial Middlebury e proteção de features. Os limites e controles negativos continuam obrigatórios; não confundir avaliador de patch ou ensaio com solucionador geral.

## Atualização C15
Consulte [CREATIVITY_15.md](CREATIVITY_15.md). Solucionador de jatos Gregory com transição fornecida, recorrência MDC de 13 números comparada com oráculo direto, restrições CCD relativas à origem global, classificação de contenção por paridade exata, cavidades faciais e articulação ideal. Preserve o contraexemplo QuadriFlow FINISHED com 24 contatos e os outliers fotográficos mesmo após filtragem; não confundir abstenção com fidelidade.

## Atualização C16
Consulte [CREATIVITY_16.md](CREATIVITY_16.md). Correção dos 24 contatos do QuadriFlow na gaiola original de 3122 quads, sem equivalência integral; ordem angular de contorno radial, recuperação de tensor nodal, tabela de ciclos 256 casos, certificados de translação curva e abstenção por sensibilidade de profundidade. Preserve negativos, inclusive a perda total de cobertura na região secundária e o RMS bruto do toro. Não confundir correção SAT com homologação.

## Atualização C17
Consulte [CREATIVITY_17.md](CREATIVITY_17.md). A ordem de vértices e faces influencia a amostragem; a ordenação canônica reproduz o RMS dos OBJ idênticos, mas não satisfaz o gate bruto anterior. A tabela C16 coincide em 256 partições com implementação independente. Mandíbula contínua, restrições de deformação exatas em duas revisões, transições Gregory recuperadas de jatos e CCD de trajetórias quadráticas por vértice. Manter falhas, especialmente QuadriFlow e outliers fotográficos.

## Atualização C18
Consulte [CREATIVITY_18.md](CREATIVITY_18.md). Grade diádica e certificados exatos cobrem todos os pares da cabeça Vesper no caminho linear exportado de 8 graus; não extrapolar à montagem ou curvas. Otimização limitada dos representantes corrigiu RMS/volume do toro com orçamento igual. Preserve os 20 contatos da triangulação nativa QuadriFlow e os negativos do prior estéreo. Regularidade de fronteira e orientação são gates adicionais a resíduos G2 nulos. Não confundir casos certificados com homologação geral.

## Atualização C19
Consulte [CREATIVITY_19.md](CREATIVITY_19.md). CCD exato estendido à montagem Vesper no caminho linear representado; correção dos 20 contatos nativos com preservação dos 2860 quads; otimização de representantes antes da emissão MDC; Labial com fundo interno separado da tampa exterior. Não confundir zero contatos com fidelidade, nem separação linear com certificação de trajetória curva/mandibular. Preserve negativos de estéreo e slivers.

## Atualização C20
Consulte [CREATIVITY_20.md](CREATIVITY_20.md). BVH inteiro e rotação racional certificam margem .001 na mandíbula Aureus ideal, com controles negativos e contenção inicial; não biomecânica ou Blender arredondado. Compensação de volume preserva os quads sem contatos, mas não recupera fidelidade local. Reposicionamento tangencial melhora slivers mantendo gates; usar amostragem local. Preservar negativos MDC e estéreo e limites artísticos.

## C21 — preflight bloqueado (não concluída)
Consulte [CREATIVITY_21_PRECHECK.md](CREATIVITY_21_PRECHECK.md). Fixture racional independente demonstra que torque antagonista não implica retenção axial. Runtime Python/Blender bloqueado antes de executar; sem nova validação binária ou promoção. C20 permanece referência histórica.
