# Aventura · Cobblemon 26.3

Modpack comunitário **experimental** para Minecraft Java 26.3, Fabric e Java
25. Ele reúne ports não oficiais e não é endossado pelos projetos originais.
Faça backup dos mundos e use uma instância separada para testar.

**Use a public.8 ou posterior.** A public.7 pode travar ao escolher um golpe na raid.
A public.1 apresentava falha de sincronização
dos treinadores e referências a sons ambientes ausentes; a public.2 podia
derrubar o cliente ao renderizar um treinador com ID inválido. A public.3 usava
Raid Dens dev.3, que podia falhar ao iniciar uma raid pelo covil.

Baixe o [arquivo `.mrpack` experimental](https://github.com/hugolsramos01-bit/aventura-modpack-26.3/releases/tag/aventura-0.7.0-26.3-public.9) e importe-o em um
launcher compatível com o formato Modrinth. Ele baixa os 19 mods fixados do
CDN do Modrinth e GitHub (incluindo raw.githubusercontent.com); os JARs não estão dentro do
arquivo. O formato `.mrpack` não é o ZIP de importação do CurseForge, portanto
não presumimos que o CurseForge o aceite. Esta distribuição pelo GitHub não
significa que o modpack tenha sido aprovado nas plataformas.

No Prism Launcher, por exemplo, escolha **Adicionar instância → Importar**,
selecione o `.mrpack` baixado e conclua a importação. O Prism pode avisar que
alguns arquivos estão hospedados fora do Modrinth e CurseForge: confira as
fontes antes de decidir se deseja continuar. O launcher baixa os mods e os
arquivos do jogo; são necessários internet e uma conta Microsoft para jogar.

Use exatamente os mesmos builds no cliente e no servidor. O perfil contém a
variante Macaw do Aventura e inclui Mega Showdown, Raid Dens, treinadores e
suas dependências. JEI é necessário no cliente e no servidor; Mod Menu é exclusivo do cliente.
Os sons privados fornecidos pelo usuário não estão incluídos.

| Port | Versão incluída na public.9 |
| --- | --- |
| Cobblemon | 1.8.4 · 26.3 dev.2 |
| Asymmetric Battles API | 1.5.1 · 26.3 dev.2 |
| Raid Dens | 0.14.4 · 26.3 dev.5 |
| RCT API / RCT Mod | 0.16.2 public.1 / 0.19.2 public.3 |
| Mega Showdown | 1.3.1 · 26.3 dev.4 candidata de recursos |
| Addon Aventura | 0.7.0 dev.1, variante Macaw |

Essas são as versões fixadas pelo pacote; versões mais novas não devem ser
consideradas compatíveis automaticamente. A lista completa e os hashes estão
em `modrinth.index.json`.

A public.9 atualiza o Mega Showdown para corrigir sons duplicados e o estado de um cristal na estrutura Wishing Weald. O cliente e servidor exatos da public.9 montada localmente concluíram uma raid offline e gravaram uma bolsa; as demais validações da public.8 abaixo são históricas.

## Estado da validação

| Cenário | Resultado e limite |
| --- | --- |
| Downloads | O Prism importou a public.8 e os 19 JARs instalados conferiram nos hashes. O cliente importado conectou a servidor dedicado offline e recebeu 1.559 treinadores. |
| Inicial e treinador | O cliente public.8 importado no Prism conectou a servidor dedicado offline e venceu uma treinadora com Pokémon de teste no nível 100. A escolha de inicial foi verificada no cliente public.7 importado. |
| Mega Evolução | Um GameTest de cliente com os JARs instalados da public.8 selecionou Mega na interface e verificou turno, vitória e reversão. |
| Raid | Cliente e servidor offline separados, usando os JARs exatos da public.8 montada localmente, derrotaram Zubat e obtiveram uma bolsa de raid com auxílio de teste no cliente. |
| Raid public.9 | O cliente e servidor exatos da public.9 montada localmente derrotaram Zubat e gravaram uma bolsa, com um auxiliar de teste opcional. |
| Pendente | Importação no aplicativo CurseForge, pressão física da tecla, captura como recompensa, multiplayer autenticado e raid com dois jogadores. |

O [histórico de validação](docs/validation-history.pt-BR.md) preserva os resultados anteriores e seus limites. O [índice dos ports](https://github.com/hugolsramos01-bit/cobblemon-26.3-ecosystem) reúne as licenças, créditos e links dos projetos.

## Roteiro curto de teste da public.9

Use uma instância separada e crie um mundo de teste com comandos habilitados.
Anote o resultado de cada etapa e guarde `logs/latest.log` se houver erro.

1. **Instalação e inicial:** importe a public.9 no Prism, abra o jogo, crie o
   mundo e escolha um Pokémon inicial. Confira se ele aparece na equipe e pode
   ser colocado para fora e recolhido.
2. **Treinador:** encontre um treinador, comece uma batalha, use golpes até
   vencer e confira se o jogo continua funcionando e se o resultado foi
   registrado. Anote qualquer recompensa recebida.
3. **Mega:** em criativo, prepare um Pokémon capaz de Mega Evoluir, sua
   respectiva Mega Stone e o acessório necessário. Em batalha, ative a Mega
   Evolução, vença e confira se o Pokémon volta à forma normal depois.
4. **Raid:** encontre um covil ou, com comandos habilitados, use as coordenadas
   inteiras `X Y Z` de um local livre no comando
   `/crd dens X Y Z boss cobblemonraiddens:zubat`. Interaja com o cristal,
   desafie o chefe e complete a batalha; confira captura/recompensa e retorno.
   Faça o teste sozinho primeiro.
5. **Com um amigo, quando possível:** ambos devem usar os mesmos builds. Entrem
   no mesmo covil, iniciem e concluam uma raid e confiram recompensas e retorno
   para os dois; testem reconexão se alguém cair durante a atividade.

Se falhar, informe a etapa, o que aconteceu e a versão do pacote; envie o
`latest.log` e, se houver, o arquivo da pasta `crash-reports`. Esses passos
registram observações do pacote instalado e complementam os GameTests descritos
abaixo. O Jade não faz parte deste pacote.

Para gerar e verificar o pacote a partir deste repositório, instale Python 3 e
execute `python verify_downloads.py` e `python build.py`. A verificação baixa os
arquivos e compara os hashes; a geração cria `dist/aventura-26.3-public9.mrpack`.

## Montagem local para CurseForge e servidor

No Windows, baixe o [código deste repositório em ZIP](https://github.com/hugolsramos01-bit/aventura-modpack-26.3/archive/refs/heads/main.zip),
extraia-o, instale Python 3 se necessário e abra `Montar-CurseForge-e-servidor.bat`.
Quando terminar, importe o ZIP `aventura-public9-local-CurseForge.zip` pelo
CurseForge em **Minecraft → Criar perfil personalizado → Importar**. Para o
servidor, use o outro ZIP gerado. Os arquivos ficam em `dist/local-assembled`.

Em qualquer sistema com Python 3, também é possível executar
`python build_local_distributions.py`. O programa baixa os
JARs fixados pelas fontes fixadas, verifica tamanho, SHA-1 e SHA-512 e cria em
`dist/local-assembled` um ZIP importável no CurseForge e um ZIP para servidor.
Ele não altera instâncias nem mundos e não sobrescreve pacotes existentes. Para
gerar outra vez, escolha outra pasta com `--output CAMINHO`.

No servidor extraído, leia a EULA do Minecraft e, se concordar, altere
`eula.txt` para `eula=true`; então execute `iniciar-servidor.bat` com Java 25.
Use os mesmos builds no cliente e no servidor. Os ZIPs gerados contêm arquivos
de terceiros: revise as licenças de todos os componentes antes de redistribuí-los.
Eles são montados localmente e não incluem as vocalizações privadas.

O formato do ZIP foi conferido, mas a importação desta montagem específica no
aplicativo CurseForge ainda precisa de validação. A instalação da versão
`.mrpack` no Prism foi verificada. O arquivo distribuído diretamente precisa ser
atualizado manualmente; ele não se atualiza sozinho pelo GitHub.

A ferramenta opcional [de teste de raid](tools/raid-smoke/README.md) é destinada
a um mundo descartável e não executa periodicamente.

O [estado da distribuição](docs/distribution-status.md) detalha os meios de
instalação testados, as verificações multiplayer pendentes e o que falta para
uma possível publicação nas plataformas.

O servidor public.8 montado localmente também iniciou em um mundo novo de teste offline, limitado ao endereço local, e registrou 1.559 treinadores. Isso valida a inicialização, não o multiplayer autenticado.

Uma raid offline com os JARs exatos dos ZIPs public.8 montados localmente derrotou Zubat e gravou uma bolsa de raid, com auxílio da ferramenta opcional de teste. Captura como recompensa e multiplayer continuam pendentes.
