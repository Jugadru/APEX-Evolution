# Checkpoint CREATIVITY 6.0 — 2026-12-09

Fonte local autorizada: APEX_Creativity_6.0_Shape_Grammar.zip
SHA-256: 52f2c41464ca1eed896b0c95ebe9926de110cffb4646d34fa858c3b18e702311

Nesta sessão de registro, o CRC do ZIP e os 128 hashes do manifesto foram verificados sem divergência. O ZIP e os assets NÃO foram enviados ao repositório público. O usuário deve disponibilizar o arquivo original em ambiente autorizado para reproduzir toda a cadeia. Não alegar que este repositório contém as 204 malhas.

## Inventário e evidências arquivadas
C6 README: 182 estudos históricos + 3 cópias de referência; 22 novos = 204 estudos/revisões + 3 referências. A contagem antiga de 180 foi corrigida. 465 hashes de três níveis históricos reportados no pacote. Python 3.13.5, Blender 5.3.0 RC f78a5e153839, Cycles CPU, seis partes verificadas. 22/22 novos OBJ sem ocorrências nos controles aplicados, 102154 triângulos, 19 fechadas e 3 abertas intencionalmente. 30 renders (20 clay, 8 zebra, 2 sketches); 9/9 testes de contratos de evidência arquivados, não testes de produção. Evidências: evidence/new.json, archive.json, detector.json, alignment.json, copy_controls.json, surface.json, cluster.json, contracts.log, blender_version.log; manifest SHA256SUMS.

## Código salvo no GitHub
Cópias dos módulos code/grammar6.py, descriptor6.py e audit6.py do ZIP. Demais scripts e arquivos binários permanecem no checkpoint original.
Nesta sessão: gramática executada com 3 e 4 nós; teste de descritor com esfera rotacionada, escalada e transladada, distância 3,1953703501155484e-16; esfera 42 vértices/80 triângulos, 48 pares candidatos, 0 contatos, 0 faces diminutas, Euler 2, 1 componente, 0 links inválidos. Não houve nova execução Blender nesta sessão de registro.

## Reutilizar os módulos
Em cópia de trabalho de skills/apex-artistic-creativity:
    python -m pip install numpy scipy trimesh
    mkdir -p sketches evidence
    python code/grammar6.py
    python code/audit6.py new /caminho/para/objs
O audit6.py retoma resultados existentes por nome; para auditoria fresca use diretório de evidências novo. Não usar cache obsoleto. Para descritor importe desc, dist, load de code/descriptor6.py. Para controles rigorosos consulte código e dados do ZIP.

## Reproduzir o laboratório completo
Extraia o ZIP em pasta separada. Dependências NumPy, SciPy, trimesh, scikit-image, SymPy, Pillow; Blender separado. A partir da raiz do ZIP extraído:
    python code/archive6.py /path/to/APEX_Creativity_5.0_Freeform_Sculpting.zip /tmp/c6archive
    python code/grammar6.py
    OPENBLAS_NUM_THREADS=1 python code/sculpt6.py
    blender -b -t 2 --python-exit-code 1 --python code/native6.py
    blender -b -t 2 --python-exit-code 1 --python code/refine6.py
    OPENBLAS_NUM_THREADS=1 python code/surface6.py
    OPENBLAS_NUM_THREADS=1 python code/cluster6.py /tmp/c6archive/L0/meshes
    OPENBLAS_NUM_THREADS=1 python code/audit6.py new meshes
    OPENBLAS_NUM_THREADS=1 python code/detect6.py
    blender -b -t 2 --python-exit-code 1 --python code/align_run6.py
    OPENBLAS_NUM_THREADS=1 python code/copy_controls6.py
    blender -b -t 3 --python-exit-code 1 --python code/render6.py
    blender -b -t 3 --python-exit-code 1 --python code/render_revisions6.py
    blender -b -t 3 --python-exit-code 1 --python code/sketch_native6.py
    python code/atlas6.py
    python code/check6.py
Para refazer audit/render, remova apenas outputs correspondentes na cópia; scripts pulam resultados já presentes. Leia README original. Não apagar evidência original.

## Referências de pesquisa do checkpoint
- Stiny & Gips / shape grammar: https://ocw.mit.edu/courses/4-540-introduction-to-shape-grammars-i-fall-2018/pages/lecture-slides-and-supplemental-readings/
- Schaefer, Ju, Warren, Manifold Dual Contouring: https://pubmed.ncbi.nlm.nih.gov/17356225/
- Gregory biquíntico: https://www.sciencedirect.com/science/article/pii/S0167839696000131
- Remalhamento anisotrópico: https://doi.org/10.1145/882262.882296
- Autodesk Class A: https://www.autodesk.com/campaigns/alias-automotive-tutorials

Referências são material de estudo; não são código incorporado nem comprovam homologação.
