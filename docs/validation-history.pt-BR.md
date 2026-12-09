# Histórico de validação (arquivado em 9 de dezembro de 2026)

Esta cópia preserva os registros anteriores. Veja o [README principal](../README.pt-BR.md) para as orientações atuais.

# Aventura · Cobblemon 26.3

Modpack comunitário **experimental** para Minecraft Java 26.3, Fabric e Java
25. Ele reúne ports não oficiais e não é endossado pelos projetos originais.
Faça backup dos mundos e use uma instância separada para testar.

**Use a public.8 ou posterior.** A public.7 pode travar ao escolher um golpe na raid.
A public.1 apresentava falha de sincronização
dos treinadores e referências a sons ambientes ausentes; a public.2 podia
derrubar o cliente ao renderizar um treinador com ID inválido. A public.3 usava
Raid Dens dev.3, que podia falhar ao iniciar uma raid pelo covil.

Baixe o [arquivo `.mrpack` experimental](https://github.com/hugolsramos01-bit/aventura-modpack-26.3/releases/tag/aventura-0.7.0-26.3-public.8) e importe-o em um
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

| Port | Versão incluída na public.8 |
| --- | --- |
| Cobblemon | 1.8.4 · 26.3 dev.2 |
| Asymmetric Battles API | 1.5.1 · 26.3 dev.2 |
| Raid Dens | 0.14.4 · 26.3 dev.5 |
| RCT API / RCT Mod | 0.16.2 public.1 / 0.19.2 public.3 |
| Mega Showdown | 1.3.1 · 26.3 dev.2 |
| Addon Aventura | 0.7.0 dev.1, variante Macaw |

Essas são as versões fixadas pelo pacote; versões mais novas não devem ser
consideradas compatíveis automaticamente. A lista completa e os hashes estão
em `modrinth.index.json`.

Em 5 de dezembro de 2026, o Prism Launcher 12.0.0 importou o `.mrpack` public.2 da
release do GitHub em uma instância separada. Os 19 JARs baixados conferiram em
tamanho, SHA-1 e SHA-512. Em teste anterior, um cliente offline externo entrou em um servidor descartável com os 19 JARs e
confirmou o carregamento de 1.559 treinadores, sem avisos de sons privados
ausentes. Aquela instância foi montada manualmente. Em seguida, a instância
public.2 importada pelo Prism também conectou a um servidor local offline, recebeu os
treinadores e permitiu escolher Bulbasaur. O `.mrpack` public.3 também foi importado no Prism e seus 19 JARs passaram
na verificação de hashes. Uma cópia com o RCT public.3 também renderizou um treinador com ID inválido
sem crashar. No cliente public.3 importado, também escolhemos um inicial,
iniciamos uma batalha contra treinadora, executamos um golpe, vimos a resposta
adversária e desistimos. O conjunto public.4 com Raid Dens dev.4 também conectou
em cliente e servidor externos offline. A interação com o covil e a exigência
de chave passaram separadamente em GameTest de cliente e servidor dedicado.
A importação do `.mrpack` public.4, vitória contra treinador, Mega e raid completa
nesse pacote e multiplayer autenticado ainda precisam ser testados. Veja o
[índice dos ports](https://github.com/hugolsramos01-bit/cobblemon-26.3-ecosystem)
para licenças, créditos e detalhes de cada projeto.

## Roteiro curto de teste da public.8

Use uma instância separada e crie um mundo de teste com comandos habilitados.
Anote o resultado de cada etapa e guarde `logs/latest.log` se houver erro.

1. **Instalação e inicial:** importe a public.8 no Prism, abra o jogo, crie o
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
arquivos e compara os hashes; a geração cria `dist/aventura-26.3-public8.mrpack`.

## Validação da public.5

O Cobblemon dev.2 corrige um crash do sensor de defesa de Pokémon do jogador observado ao iniciar uma raid. O JAR instalável exato passou em um GameTest de cliente e servidor dedicado que abriu a batalha e verificou a memória da IA; também iniciou em um servidor offline separado com um conjunto semelhante que usava Mega Showdown dev.1 e continha também dois mods exclusivos do cliente. Isso não valida uma raid completa, vitória contra treinador, Mega Evolução ou multiplayer autenticado na public.5. O `.mrpack` public.5 ainda não foi importado em um launcher.

Um GameTest separado do Mega Showdown usou posteriormente o JAR exato do Cobblemon da public.5, conferido por SHA-256. Ele passou pela Mega Evolução na interface e rede de batalha, turno no Showdown, vitória e reversão na equipe. O código e ambiente de desenvolvimento do Mega Showdown foram testados isoladamente, sem todos os mods do pacote public.5 instalado.

Outro GameTest carregou os outros 12 JARs da public.5 (hashes verificados) junto do JAR público do Cobblemon e do projeto de desenvolvimento do Mega Showdown. Mega Evolução, vitória e reversão passaram. O cenário ainda não valida o `.mrpack` instalado nem o JAR publicado do Mega Showdown. Uma tentativa inicial com Jade 26.3.5, que não integra o pacote, revelou incompatibilidade de inicialização entre Jade e Raid Dens; Jade foi removido antes do teste que passou.

## Validação da public.6

A public.6 atualiza o Raid Dens para dev.5, corrigindo a incompatibilidade de inicialização com Jade. O Jade não está incluído. O JAR exato do Raid Dens dev.5 e os demais componentes da public.5 foram carregados com Jade num GameTest de desenvolvimento do Mega Showdown, que passou em Mega Evolução, vitória e reversão. Separadamente, os testes de desenvolvimento do Raid Dens passaram em servidor e cliente com e sem Jade. Essas verificações não validam o JAR instalado do Mega, uma raid completa ou multiplayer autenticado.

O arquivo public.6 publicado foi baixado novamente do GitHub; arquivo, versão, 19 caminhos únicos e SHA-256 foram conferidos. Essa verificação não substitui a importação em um launcher.

Um servidor dedicado offline descartável iniciou e encerrou normalmente com os 17 JARs de servidor exatos da public.6, todos conferidos pelo SHA-512 do manifesto. Nenhum cliente conectou nesse teste de inicialização.

Em 9 de dezembro de 2026, o Prism Launcher 12.0.0 importou o `.mrpack` public.6 publicado em uma instância separada. Os 19 JARs baixados conferiram em tamanho, SHA-1 e SHA-512 com o manifesto. A importação, por si só, não valida a jogabilidade.

## Correção de conexão na public.7

A public.6 marcava JEI incorretamente como exclusivo do cliente. Com um servidor exato de 17 mods da public.6, o cliente importado no Prism desconectou durante a sincronização de receitas quando o JEI acessou uma tag vanilla não vinculada. Ao adicionar o mesmo JAR do JEI ao servidor local descartável, o cliente permaneceu conectado e recebeu 1.559 treinadores. A public.7 marca JEI como necessário nos dois lados.

Em 9 de dezembro de 2026, o Prism Launcher 12.0.0 importou o `.mrpack` public.7; os 19 JARs do cliente conferiram com os hashes do manifesto. O cliente importado conectou a um servidor offline descartável com os 18 JARs exatos de servidor, recebeu 1.559 treinadores e escolheu um inicial. Em outra sessão, derrotou uma treinadora RCT usando um Charizard de nível 100 criado por comando. Também abriu uma toca de Zubat criada por comando e entrou na arena da raid. A batalha da raid não iniciou nessa tentativa de automação; isso, por si só, não comprova defeito no mod. Raid completa, Mega Evolução nesse pacote instalado exato e multiplayer autenticado continuam sem validação.

Depois, um GameTest separado de cliente Fabric carregou os 19 JARs da public.7 (o artefato Fabric API do Maven foi comparado ao JAR importado). Num mundo integrado de teste, a Mega Evolução foi selecionada na interface e o teste verificou turno no Showdown, vitória e reversão. Outro cenário cliente-servidor de teste abriu uma toca de Zubat e iniciou uma batalha de raid enviando o pacote de desafio; as interações com e sem chave também passaram. Uma primeira execução registrou exceções na inicialização de treinadores no servidor de teste; após antecipar a inicialização da ponte exclusiva do teste, os cenários passaram e 1.559 treinadores foram registrados. Outra execução chamou o processamento de soltura da tecla de enviar Pokémon mirando no boss e abriu a batalha. Isso simula a rotina de soltura, não uma pressão física da tecla, e não testa vitória ou recompensas da raid. Multiplayer autenticado e raid completa continuam pendentes.

Um teste ampliado da raid no mesmo processo não chegou ao primeiro golpe: a batalha foi encerrada como fuga. O diagnóstico mostrou o combate do servidor encontrando o boss como entidade do mundo do cliente, resultado compatível com estado compartilhado entre cliente e servidor no mesmo processo de teste. Isso não estabelece o comportamento em um servidor dedicado separado; ainda falta testar a raid com processos separados.

## Correção de alvo da raid na public.8

A public.8 atualiza Asymmetric Battles para dev.2. Num teste offline em processos separados, usando os mods da public.7 com esse candidato no cliente e no servidor, um auxiliar de teste abriu uma toca de Zubat, escolheu um golpe pela interface, venceu e selecionou a recompensa em item. Uma bolsa de raid estava no inventário salvo. A public.8 ainda precisa ser importada em launcher e testada em multiplayer autenticado.
