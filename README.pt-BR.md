# Aventura · Cobblemon 26.3

Modpack comunitário **experimental** para Minecraft Java 26.3, Fabric e Java
25. Ele reúne ports não oficiais e não é endossado pelos projetos originais.
Faça backup dos mundos e use uma instância separada para testar.

**Use a public.2 ou posterior.** A public.1 apresentava falha de sincronização
dos treinadores e referências a sons ambientes ausentes.

Baixe o [arquivo `.mrpack` experimental](https://github.com/hugolsramos01-bit/aventura-modpack-26.3/releases/tag/aventura-0.7.0-26.3-public.2) e importe-o em um
launcher compatível com o formato Modrinth. Ele baixa os 19 mods fixados do
Modrinth, GitHub e repositório Maven da Fuzs; os JARs não estão dentro do
arquivo. O formato `.mrpack` não é o ZIP de importação do CurseForge, portanto
não presumimos que o CurseForge o aceite. Esta distribuição pelo GitHub não
significa que o modpack tenha sido aprovado nas plataformas.

Use exatamente os mesmos builds no cliente e no servidor. O perfil contém a
variante Macaw do Aventura e inclui Mega Showdown, Raid Dens, treinadores e
suas dependências. JEI e Mod Menu estão marcados como exclusivos do cliente.
Os sons privados fornecidos pelo usuário não estão incluídos.

Um cliente offline externo entrou em um servidor descartável com os 19 JARs e
confirmou o carregamento de 1.559 treinadores, sem avisos de sons privados
ausentes. A instância foi montada manualmente; a importação do `.mrpack`, uma
raid real e o multiplayer autenticado ainda precisam ser testados. Veja o
[índice dos ports](https://github.com/hugolsramos01-bit/cobblemon-26.3-ecosystem)
para licenças, créditos e detalhes de cada projeto.

Para gerar e verificar o pacote a partir deste repositório, instale Python 3 e
execute `python verify_downloads.py` e `python build.py`. A verificação baixa os
arquivos e compara os hashes; a geração cria `dist/aventura-26.3-public2.mrpack`.
