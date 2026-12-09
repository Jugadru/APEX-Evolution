# AGL — operational graphics skills (through AGL-003.3 REV11)

Catalog transfer, 2026-12-09. Public technical knowledge only; no GLBs, images, texture banks, private sources, or binaries. These are scoped historical results, not new modeling, model-weight training, Class-A, or production approval. Local ZIP CRC and SHA-256 verified; a full audit_rev11.py replay exceeded the environment time limit during this catalog task, so no new native/audit PASS is claimed. Source CI metadata rechecked earlier; retain all historical failures. DV26/DV29 remain open.

## Evidence anchors
- APEX_AGL-003.2_evidencias.zip: SHA256 00cd9620664cc6106595c3577ae184bc478a3af9bb009f0751acfac924827432.
- APEX_AGL-003.3_REV4_evidencias.zip: 5f51a074ecdc0c6b9bdcff7318bc882c5c8846356eee065851fb27376921c71d.
- APEX_AGL-003.3_REV8_evidencias.zip: f9e4bdd56e095a51732eacefcb9c5c734eee96c36269739e4cfd29540ecba56b.
- APEX_AGL-003.3_REV10_evidencias.zip: e6c4b8fe56fad9e589fc1a7db0eabfc15cd4b09164544767d76ef4afe5e36084.
- APEX_AGL-003.3_REV11_evidencias.zip: 3cbdea2189b8f4c57678055f23c8333a8c39e095c4777bc71015af27e97c128b.
- Source CI 48191249924, commit 593fd0e14cdeef7ff69ac83019adf15c58df7c33; Godot 4.7.2 Compatibility / llvmpipe. Original gates MAE<=8, P95<=32; no physical GPU claim. Packages remain local, not hosted here. Recover source archives under authorized access.

## AGL-UV-01 — Atlas por ilha e suporte bilinear certificado
Status: SCOPED. Tags: uv, mipmaps, textures.

Evidence: 5.763 ilhas; 69.156 verificações de suporte base/tail/coverage, margem mínima 3 texels; etapa separable do CI 48191249924 PASS.

Limits: A prova cobre taps explícitos e UV limitado à caixa certificada, não qualquer filtro de hardware.

Reuse: Preservar UV original e identidade das ilhas; auditar ocupação, margens, hashes e taps por nível.

## AGL-PBR-02 — Empacotamento ORM e normal RG8 positiva
Status: SCOPED. Tags: pbr, normal, tangents.

Evidence: ORM R=AO G=roughness B=metallic; RG8 XY, reconstrução Z positiva; erro adicional máximo de quantização do tail 0,154748°, zero acima de 1,5°.

Limits: Não implica equivalência de normais em todo domínio, BC7 residente ou VRAM física; RG8 positivo não representa normal de Z negativo.

Reuse: Validar domínio, espaço linear/sRGB, tangentes, erro angular e leitura nativa; nunca só contar bytes.

## AGL-FILTER-03 — Quadratura bidimensional anisotrópica isolada
Status: SCOPED. Tags: pbr, shader, mipmaps.

Evidence: Até 8 taps principais ×2 transversais; eixo menor abs(det)/major; albedo de cobertura da própria ilha; 108/108 PBR, MAE máximo 5,525782, P95 31 no REV8 e etapa independente CI PASS.

Limits: Aprovação visual não prova ganho de velocidade; antigo filtro 1D 100/108, custo adicional observado.

Reuse: Conservar baseline, medir footprint e comparar self/cross, máscaras, A/A e IDs antes de aceitar.

## AGL-COVER-04 — Contaminação convencional e recuperação compacta
Status: SCOPED. Tags: atlas, albedo, filtering.

Evidence: REV7: mip 6 do 2012 L1 tem média de 23,46% de suporte de outras ilhas inferido; recuperação albedo 512², ORM e normal isolados, 108/108 PBR no CI 48151389239.

Limits: Estatística de células box, não peso real da GPU; compacta ainda usa textura convencional; não confundir com isolada.

Reuse: Ablar canais; distinguir vazios, doadores e filtragem; não reproduzir contaminação como objetivo artístico.

## AGL-INDEX-05 — Geometria indexada e diagnóstico independente
Status: SCOPED. Tags: topology, mesh, identity.

Evidence: REV11: 113.568→49.387 vértices PBR, 37.856 triângulos inalterados; 108/108 PBR, 708/708 imagens iguais a REV10 e 708/708 A/A; atributos expandidos conferidos no Godot.

Limits: Malha diagnóstica deindexada permanece residente; redução não é VRAM total nem contagem física de invocações.

Reuse: Deduplicar por todos os atributos PBR e preservar ordem, UV, tangentes, ilhas, IDs e malha diagnóstica.

## AGL-MM-06 — Instanciamento por componente articulado
Status: SCOPED. Tags: rendering, articulation, multimesh.

Evidence: REV10: 40 monopostos 3.000→75 draws, 273.760 triângulos; 39.360 transformações verificadas e 72/72 imagens de movimento iguais.

Limits: Não equivale a física de suspensão nem ganho de FPS; capacidade persistente não comprova GPU persistent mapped.

Reuse: Manter hierarquia lógica; sincronizar transforms globais, manter pivôs e comparar passes de IDs e PBR.

## AGL-CULL-07 — Seleção conservadora e instanciamento adaptativo
Status: PRELIMINARY. Tags: visibility, culling, multimesh.

Evidence: REV11: seis modelos/LOD, 40 carros, 251.816 triângulos; vista restrita 12 selecionados, 75.712 triângulos MM; 270/270 imagens entre rotas iguais.

Limits: Sombras, reflexos, câmeras arbitrárias não testados; limiar >=3 heurístico; mapa de ID individual tem falha de cobertura.

Reuse: Atualizar AABB dos componentes articulados, testar planos, validar cada passe, medir custo e fallback.

## AGL-ID-08 — Identidade conjunta e cobertura diagnóstica
Status: NEGATIVE_CONTROL. Tags: identity, rasterization, qa.

Evidence: REV11: 1.366.595 pixels comuns sem associação incorreta; um pixel extra em (775,258) na vista intermediária de 40 carros, cinco grupos de captura falhos. PRIMITIVE_ID não reconhecido no Compatibility testado.

Limits: Igualdade entre duas rotas não garante cobertura correta. Identificação individual BLOCKED.

Reuse: Exigir igualdade de máscara, unicidade por veículo/ilha/triângulo; não tolerar pixel extra nem remover IDs.

## AGL-DEPTH-09 — Estabilidade de profundidade e ordem de submissão
Status: NEGATIVE_CONTROL. Tags: depth, rasterization, diagnostics.

Evidence: REV8: sete pixels de IDs mudaram com reordenação; seis diferenças teóricas abaixo de passo depth24; far 4000→100 eliminou divergências em diagnóstico.

Limits: Formato depth real não confirmado; mudança da câmera não é correção homologada.

Reuse: Preservar ordem e câmera de qualificação; isolar projeção e precisão, auditar empates e bordas.

## AGL-ABBA-10 — Benchmark alternado com controles de carga
Status: SCOPED. Tags: performance, benchmark, qa.

Evidence: REV11 80 recibos ABBA/BAAB; 40 estáticos 82,5105→77,109 ms, ambos blocos favorecem indexação; articulado 84,074→73,2035 ms agregado, blocos discordam.

Limits: llvmpipe e cadência de quadro, não GPU física; sem comparação direta compacta; bloqueio de desempenho aberto.

Reuse: Alternar ordem, preservar carga e imagens, registrar medianas/P95 e razões por bloco; não comparar sessões como pares.

## AGL-SIMD-11 — SIMD de mipmaps e matrizes
Status: SCOPED. Tags: simd, buffers, compiler.

Evidence: REV9 AVX2 redução box RGBA8 12/12; REV10/11 SSE2 transposição 39.360 matrizes, 12/12 com fallback escalar, igualdade byte a byte.

Limits: Microkernels offline, não integrados no runtime, não ganho de FPS.

Reuse: Verificar referência escalar, sobras, dispatch e fallback; medir integração separadamente.

## AGL-QA-12 — Proveniência e qualificação independente
Status: SCOPED. Tags: qa, provenance, regression.

Evidence: CI 48191249924: separable PBR/support PASS nas 3 famílias, comparador direcional antigo FAIL nas 3; REV10/11 pacotes auditados historicamente.

Limits: CI global vermelho; não homologar produção. Importação e checks matemáticos não são avaliação artística independente.

Reuse: Fixar SHA, preservar originais, capturas A/A, hashes, relatórios, critérios e negativos; separar gates por estágio.

## Recovery and verification
Read destination repository rules, source README and provenance, validate ZIP hashes, recover original CI archives. REV11: python audit_rev11.py DATA_DIR; python audit_separable_ci.py ZIP1 ZIP2 ZIP3 --out ci.json. Native scripts include indexed_adapter.gd, indexed_component_multimesh_scene.gd, mixed_scene.gd, mixed_adaptive_scene.gd, mixed_aligned_scene.gd; use exact native runtime and original input data. No gate reduction, no automatic merge, no promotion or AGL-003.4.
