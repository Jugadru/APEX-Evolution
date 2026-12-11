# Registro de aprovação — 2026-12-11

O proprietário aprovou integralmente o roadmap e autorizou o início da G4.14 e o armazenamento no APEX. As metas propostas são adotadas como contratos de trabalho; nenhuma etapa é homologada por esta aprovação. A versão original da proposta segue abaixo integralmente, preservando seu estado histórico na data de redação.

---

# APEX — MASTER SCULPTOR | Roadmap automotivo 2.0

Data: 2026-12-11. Estado: PROPOSTA, aguardando aprovação. Não é homologação, release ou alteração do Plano Mestre. Nenhuma modelagem nova executada para este documento.

## 1. Diagnóstico e escopo

O G4 acumulou competências geométricas, porém a evolução visual permanece modesta. A comparação nativa G4.12/G4.13 mostra que liberdade dimensional ajuda na postura, mas não elimina a aparência procedural. Cabine destacada, reflexos concentrados, recortes genéricos, rodas em forma de ventilador e transições de fascia são defeitos de projeto e superfície, não de mera resolução. O G4.13 é um protótipo de carroceria, não substituto funcional do G4.12: 24 componentes de roda e 34 do interior foram reaproveitados, mas a mecânica completa não foi transferida. O G4.12 permanece linha de referência anatômica; o G4.13 permanece linha livre de proporções. Nenhum arquivo aprovado de produção deve ser alterado.

O catálogo APEX-Evolution recuperado no commit d9d7f9fbff6369e00f14df847a87f9091f51b46b contém 847 registros: 559 SCOPED, 89 PRELIMINARY, 179 NEGATIVE_CONTROL, 9 INCONCLUSIVE, 11 OPEN. Estes não são 847 competências homologadas. DV26 (referência industrial calibrada) e DV29 (crítica artística independente) seguem abertos. A estratégia agora é aplicar o que existe no carro, não fazer laboratórios sem retorno.

## 2. Regras de arquitetura

- A liberdade dimensional permanece: não herdar comprimento, bitola, entre-eixos ou altura da G4.12. Fixar novas dimensões após escolha estética e análise de embalagem mecânica. Alterações posteriores são controladas por dependências, não proibidas.
- Uma referência principal coerente por conceito, mais referências auxiliares por componente. Ferrari 296 GT3 como hipótese inicial, não obrigação estética. Usar fotos autorizadas para estudo; geometria, marcas e texturas de terceiros apenas com direitos compatíveis. IA 2D não é render do BLEND nem referência física calibrada.
- Definir linhas semânticas e volumes antes dos polígonos. SubD, NURBS/Bézier/Gordon, escultura livre, CAD B-rep e malha direta são opções; nenhuma universal. A superfície mestre representa a forma; os painéis derivados representam a anatomia; as malhas de exportação não substituem fontes.
- Separar `design_master`, `surface_master`, `panel_assembly`, `mechanical_assembly`, `visual_mesh`, `physics_proxy`, `lods` e `materials`. IDs, unidades, eixos, transformações, procedência e interfaces explicitados em manifestos. Cada peça declara representação, dependências e contratos de folga.
- Não preservar uma forma defeituosa só porque seu hash é conhecido. Congelar e testar peças fora do escopo; substituir conscientemente partes autorizadas. Manter os testes históricos para os respectivos checkpoints e critérios novos pré-fixados para novos modelos.
- Blender/Python reais para modelagem, Godot real para validação nativa; sem substituir por imagens IA ou Work. Comparações devem usar as mesmas câmeras, iluminação e conteúdo quando possível. Entregar PNGs individuais, contato, BLEND, scripts e relatório; verificar arquivos e links.
- Sem publicar ativos, alterar main, integrar ao Asset Factory ou promover produção sem autorização e evidências.

## 3. G4.14 — Professional Surface Architecture (programa de 12 frentes)

Cada frente produz geometria visível no mesmo carro, salvo pré-requisitos de medição. Não há obrigação de produzir todas em uma única sessão: checkpoints A–L ficam auditáveis e reabertos até resolver seus bloqueios. Mínimo de duas alternativas quando a escolha técnica ou artística é incerta, renderizadas em condições iguais. Se nenhuma vencer, não promover por contagem de testes.

| ID | Frente | Trabalho e entrega | Gate proposto |
|---|---|---|---|
| 14.A | Referências e intenção | Dossiê de ano/configuração, licença, câmeras, escala, vistas reservadas; ficha de identidade e antiobjetivos (bigode, cabine oval, brinquedo). | Origem e incerteza para todos os landmarks; sem misturar vistas incompatíveis. |
| 14.B | Proporções livres | Três blockouts completos em clay, volume de cockpit, rodas, embalagem, overhangs, altura, bitolas. | Revisão frontal/lateral/topo/traseira/3/4; escolher uma composição com justificativa e comparação G4.13. |
| 14.C | Rede semântica | Curvas de teto, cintura, ombros, capô, arcos, base de vidro, vincos, tomadas e seções; tangentes e curvatura. | Rede com IDs, sem cruzamentos não intencionais, seções coerentes, contornos independentes. |
| 14.D | Shootout de superfícies | SubD de quad cage, patches NURBS/Bezier/Gordon e solução híbrida no mesmo módulo difícil do GT, com mesmo alvo. | Comparar erro, reflexos, editabilidade, custo e costuras; demonstrar fonte editável; nenhum vencedor só por densidade. |
| 14.E | Superfície mestre | Reconstruir o volume inteiro sem depender de um único heightfield ou extrusão; transições de seções, formas dobradas, região traseira. | Casca de clay integrada, interfaces declaradas, sem inversões e sem contatos indevidos detectados nos testes definidos. |
| 14.F | Cabine anatômica | Volume trapezoidal arredondado, base integrada, teto firme, para-brisa e vidro lateral distintos; pilares reais. | Contornos em vistas múltiplas, seção de ocupante, base sem degrau artificial, geometria protegida por região. |
| 14.G | Dianteira | Para-lamas com arcos, capô e nariz, fascia contínua e caixas de luz/ductos, transições de canto. | Arco conectado e inspeção real de cavidades; reflexos sem defeitos críticos. |
| 14.H | Flancos | Portas recortadas, ombros e cintura, canal e tomada lateral, soleira e integração com arcos. | Sem efeito bigode na linha de cintura; junta e abertura reais; seção e vistas close. |
| 14.I | Traseira | Haunches, deck, cauda, para-choque e volumes do difusor; zonas de escape e suporte. | Integridade dos encontros, envelopes plausíveis; ausência de extremidades suspensas sem suporte. |
| 14.J | Partição e retopologia | Curvas de corte, quad loops seguindo a anatomia, zonas de poles, bordas de suporte, tesselação adaptativa. | Interfaces correspondentes, nenhuma perda de recorte, fontes editáveis, normal/chord auditados. |
| 14.K | Revisão da forma | Clay, zebra em dois eixos, mapas de curvatura, wireframe, vistas reservadas e seções. | Comparar os três blockouts e a montagem selecionada; rejeitar reflexos concentrados e caricaturas; revisão humana quando disponível. |
| 14.L | Protótipo integrado | Montar todo exterior em BLEND, exportar diagnóstico GLB, reproduzir auditorias, apresentar alternativas e falhas. | Native reopen, zero índices inválidos e faces degeneradas sob limite histórico; aprovação visual própria e independente separadas; nenhum avanço a acabamento se volume primário falhar. |

G4.14 não é produção. É a mudança de arquitetura artística, com o veículo inteiro visível. Não se exige que o primeiro blockout seja um veículo mecanicamente completo. Não se permite declarar que o G4.13 já resolveu as deficiências.

## 4. Roadmap macro — da forma ao veículo jogável

| Fase | Programa | Entregas e critério de saída |
|---|---|---|
| G4.15 | Advanced Panel Architecture | Capô, portas, para-lamas, tampas, flange, vedação, juntas, espessura e recortes. Classificar G0/G1/G2, contatos intencionais, testar folga e desmontagem estática. |
| G4.16 | Optical & Glazing Anatomy | Vidros fechados independentes, pilares, molduras, vedações, projetores, lentes, refletores, DRL, luz de chuva. Seções e envelopes; sem afirmar fotometria homologada. |
| G4.17 | Wheel & Tire Anatomy | Rodas forjadas, raios com transição e seção, cubos, porca central, pneus deformáveis visuais, disco, pinça, válvula, fixações. Rodas rotacionam, pinças não; checar envelopes. |
| G4.18 | Aerodynamic Body Architecture | Splitter, canards, canais, radiadores, saídas, assoalho, difusor, asa e suportes. Superfícies e dutos tridimensionais contínuos, sem interseção indevida; CFD separado e sem promessa de coeficientes. |
| G4.19 | Cockpit & Ergonomics | Banco, posição do piloto, volante, coluna, pedais, painel, cintos, gaiola, extintor, comandos, cabos. Envelopes de cabeça/mãos/pés e visibilidade; montagem coerente com novo chassis. |
| G4.20 | Chassis & Powertrain | Monocoque/chassis, subchassis, motor, câmbio, diferencial, semieixos, arrefecimento, escapes, suportes. Reintegrar conhecimento G4.3, não forçar seus tamanhos; separar visual, massa e colisão. |
| G4.21 | Mechanical Articulation | Hardpoints, bandejas, tirantes, manga, molas, amortecedores, direção, rotação de roda, curso, portas/volante. Testar estático, trajetórias e envelopes contínuos quando aplicáveis; não confundir amostragem com certificado. |
| G4.22 | Surface & Material Realism | Pintura multicamada, metal, vidro, borracha, carbono, superfícies usinadas, decals autorais, luzes e sujeira controlada. Comparar sob HDRI e luz fixa, sem camuflar defeitos de forma. |
| G4.23 | UV & Baking | UV0 sem degenerações nas faces texturizadas, densidade coerente, atlas e UV2 onde contrato exige, margens e mips, MikkTSpace, AO, normal, roughness, metallic, emissão; verificar buffers e texturas importados. |
| G4.24 | LOD & Runtime Assets | Derivar LODs do master, preservar bordas UV0, materiais, articulações e silhueta; UV2 por LOD se necessário. Variações garagem/pista/estratégia, memória, draw calls, desempenho real. |
| G4.25 | Godot Vehicle Digital Twin | Cenas nativas, coordenadas/pivôs, slots de peças, catálogo, colisão física independente, oficina, visualização desmontada, danos visuais controlados. Importador do editor e runtime, regressões no hardware disponível. |
| G4.26 | Professional Acceptance & Transfer | Auditoria final independente, comparação com referências reservadas, testes de produção, documentação e pacote original; repetir método em um segundo conceito diferente, sem transformar GT em molde universal. Gate para proposta de promoção, não autorização automática. |

Trilhas transversais em todas as fases: referência/procedência, crítica artística, memória de evidências, integridade, comparação e reprodução. Cada fase tem subcheckpoints próprios antes da execução. A fase seguinte só começa quando bloqueios de seu pré-requisito estiverem resolvidos ou quando um experimento explicitamente independente for autorizado.

## 5. Gates — critérios propostos, a congelar antes dos experimentos

1. **Arte (A)**: rubrica 0–5, 10 dimensões: proporção, silhueta, cabine, dianteira, flancos, traseira, qualidade das transições, integração de componentes, detalhes, identidade. Na G4.14, avaliar apenas dimensões pertinentes ao clay, sem dar nota de material ou interior inexistente; alvo inicial média >=4/5 e nenhuma dimensão aplicável abaixo de 3/5, sujeito à aprovação humana prévia. Exigir comparação visual cega com baseline e referência; se não há avaliador independente, DV29 = NOT_RUN, não inventar nota. Proibir defeitos críticos (bigode, cabine destacada, extremidades dobradas, recortes falsos), mesmo com média elevada.
2. **Fidelidade (F)**: se reconstrução de uma referência calibrada, IoU >=0,95 e erro médio de landmarks <=1% do entre-eixos em vistas confiáveis, limites sugeridos pelo protocolo original; registrar erro máximo e P95, perspectivas/oclusão e vistas reservadas. Para conceito original, usar as vistas-alvo do projeto, não medir semelhança literal com Ferrari como qualidade; calibração digital não fecha DV26.
3. **Superfícies (S)**: classificar junções; para suaves G2 iniciar com gap <=1e-6 m, ângulo <=0,1°, diferença de tensor de curvatura <=0,01 m^-1 onde a representação e o contrato permitem, conforme gates SM históricos. Diferenciar limite amostrado de prova contínua; outros contratos para vincos e folgas. Tesselação inicial chord <=0,75 mm em superfícies visíveis quando referência analítica existe; erro angular local <=5° nas zonas de trim correspondentes. Não substituir gates históricos se reutilizar seus casos.
4. **Geometria (G)**: finitude, topologia, índices, winding, ausência de faces abaixo ou iguais a 1e-12 m², classificação de bordas, componentes, interseções não intencionais e contenção; 100% das interfaces que foram definidas como coincidentes devem preservar identidade canônica; sólidos exigem manifold e volume positivo quando apropriado. Aberturas de painéis não são automaticamente defeitos. Para escultura correspondente, manter dot mínimo .8 do G4.12, adicional aos critérios próprios, não usar para comparar topologias distintas.
5. **Mecânica (M)**: todos os IDs/pivôs esperados, envelopes de articulação declarados, folga mínima de projeto por componente congelada e medida; distinguir amostrado, contínuo e físico. Nenhum caso de contato não intencional nos testes exigidos; dinâmica real não é comprovada por uma cena visual.
6. **Produção (P)**: 100% dos atributos exigidos por peça/LOD válidos, zero UV degenerado ou overlap não permitido, padding comprovado para mips alvo, tangentes e normais coerentes, comparação de material e silhueta pós-import, orçamento definido por câmera/carga/hardware, não por número arbitrário de triângulos. Meta preliminar 60 FPS (16,67 ms total por frame) e testes de 1/24/40 carros separados, medir p50/p95/p99, VRAM, draw calls e gargalos; confirmar hardware antes de homologar. Não confundir esse objetivo com simulação 32x.
7. **Reprodução (R)**: archive CRC, SHA-256, versões de binários, logs, origem, critérios congelados, candidatos reprovados, código e modelo editável, manifests, auditorias nativas e relatório por etapa. Nenhuma evidência fictícia; bloqueios marcados BLOCKED/NOT_RUN/FAIL/INCONCLUSIVE.

## 6. Fluxo de sessão e definição de pronto

Recuperar memória e checkpoint → identificar defeito e escolher habilidade relevante → congelar entradas, escopo e métricas → construir no Blender → render clay e multivista → comparar alternativas em condições iguais → corrigir causas e repetir → auditar reabertura e exportação conforme fase → entregar artefatos e autocrítica → registrar habilidade e contraexemplo no APEX-Evolution quando houver evidência nova. Cada checkpoint deve mostrar um ganho concreto no carro ou demonstrar por que a tentativa falhou; não substituir execução por promessa, nem apresentar apenas novos estudos de laboratório. Não promover sem gate essencial executado e aprovado. Relatórios de validação técnica e revisão visual independentes.

Pacote mínimo por checkpoint: `README.md`, `design_manifest.json`, `gates.json`, `candidate_*.blend` quando disponíveis, master editável, scripts, `audit.json`, `SHA256SUMS`, logs, `front.png`, `side.png`, `rear.png`, `top.png`, vistas 3/4 e close aplicáveis, clay e wireframe, comparação lado a lado. Disponibilizar links individuais dos PNGs e arquivo ZIP. Se prévia não aparecer, não alegar que usuário a viu. GLB apenas quando efetivamente exportado e verificado.

## 7. Fontes e estado

- APEX-Evolution: https://github.com/Jugadru/APEX-Evolution/blob/d9d7f9fbff6369e00f14df847a87f9091f51b46b/ARTISTIC_MEMORY.md ; ARTIST_SKILL.md e registry.json no mesmo commit.
- APEX_SIMULATION_PLANO_MESTRE_3_0_2026-12-07.md, seções 15–17; APEX_AUTOMOTIVE_ARTIST_PROTOCOL_1.0.md.
- Comparação nativa e relatório G4.13: APEX_G4_13_Free_Proportion/comparison.png e README.md; registros históricos G4.3–G4.13.
- Autodesk Alias: https://help.autodesk.com/cloudhelp/2026/CHS/Alias-Getting-Started/files/theory-builders/GUID-64611955-D2CC-44F2-98F0-D4F1FE931D8B.html e https://help.autodesk.com/cloudhelp/2025/ENU/Alias-Video-Tutorials/files/essential-concepts/continuity-g0-g1-g2-g3.html .
- Blender Subdivision Surface: https://docs.blender.org/manual/en/4.2/modeling/modifiers/generate/subdivision_surface.html . Godot: https://docs.godotengine.org/en/stable/tutorials/assets_pipeline/importing_3d_scenes/import_configuration.html .

Todos os números novos de aceitação são propostas, não resultados. A execução de G4.14–G4.26 não começou neste documento. Não houve novos testes Blender/Godot, mudança no GitHub, publicação, merge ou alteração de pesos de IA. O roadmap não substitui os bloqueios existentes do projeto.
