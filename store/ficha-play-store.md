# MasterPlay: ficha de cadastro na Google Play

Tudo o que o Play Console pede, na ordem em que aparece. Copie e cole os textos.
Os campos com **⚠ PREENCHER** dependem do endereço onde o site for publicado.

---

## 1. Dados do app (Criar app)

| Campo | Valor |
|---|---|
| Nome do app | `MasterPlay: Player de Mídia` |
| Idioma padrão | Português (Brasil) – pt-BR |
| App ou jogo | App |
| Gratuito ou pago | Gratuito |
| Nome do pacote (vem do arquivo .aab) | `com.masterplay.player` |
| Arquivo para enviar | `MasterPlay-play-1.0.0.aab` (versão 1.0.0, código 1) |

> O nome do pacote é definitivo depois do primeiro envio. Se quiser outro, me avise antes de enviar.

---

## 2. Página da loja (Presença na loja → Página principal da loja)

### Nome do app (máx. 30 caracteres)

```
MasterPlay: Player de Mídia
```

### Descrição curta (máx. 80 caracteres)

```
Player de vídeo para suas listas, guia de programação e biblioteca pessoal.
```

### Descrição completa (máx. 4.000 caracteres)

```
MasterPlay é um player de mídia moderno para celular, tablet e Android TV. Ele organiza o conteúdo que você já tem — listas de reprodução, servidores de mídia e a sua coleção pessoal de vídeos — em uma interface bonita, rápida e fácil de usar.

IMPORTANTE: o MasterPlay é somente um player. O app vem vazio e não fornece, hospeda nem vende canais, filmes, séries ou qualquer outro conteúdo. Use apenas fontes que você tem direito de acessar.

▶ SUAS FONTES, UM CATÁLOGO SÓ
• Listas M3U e M3U8 por endereço ou arquivo do aparelho
• Servidores de mídia com usuário e senha
• Biblioteca pessoal: com o MasterPlay Server (opcional), os vídeos das pastas do seu computador aparecem no app, com capas, temporadas e episódios
• Várias fontes juntas: o conteúdo de todas aparece organizado em um só lugar

▶ EXPERIÊNCIA DE CINEMA
• Página inicial com destaques, "Continue Assistindo" e fileiras por categoria
• Detalhes com sinopse, elenco, temporadas e episódios
• Busca rápida em todo o catálogo
• Favoritos e listas personalizadas ("Minhas listas")

▶ GUIA DE PROGRAMAÇÃO
• Grade completa no formato XMLTV
• O que está passando agora e a seguir, direto na lista
• Lembretes antes de um programa começar

▶ PARA TODA A FAMÍLIA
• Perfis separados, cada um com seu histórico e suas listas
• Perfil infantil
• Controle parental com PIN para perfis e categorias

▶ RECURSOS DO PLAYER
• HLS, MPEG-TS, MP4, MKV e outros formatos suportados pelo Android
• Legendas e múltiplas faixas de áudio
• Modo mosaico com até 4 vídeos ao mesmo tempo
• Timer para dormir (15, 30, 60 ou 90 minutos)
• Picture-in-picture

▶ FEITO PARA A TV
• Interface para controle remoto no Android TV
• A mesma conta, os mesmos perfis e o mesmo progresso no celular e na TV

▶ PRIVACIDADE
• Sem cadastro, sem anúncios e sem rastreamento
• Seus dados ficam no seu aparelho (ou no seu próprio servidor)

O MasterPlay é gratuito e não exibe anúncios.

Sinopses e imagens: This product uses the TMDB API but is not endorsed or certified by TMDB.
```

### Recursos gráficos

| Item | Exigência da Play | Arquivo |
|---|---|---|
| Ícone do app | PNG 512×512, até 1 MB | `assets/store/icon-512.png` |
| Gráfico de recursos | PNG/JPG 1024×500 | `assets/store/feature-graphic.png` |
| Capturas do celular | 2 a 8, PNG/JPG, 9:16 | `assets/store/phone-01.png` … `phone-07.png` (1080×1920) |
| Capturas de tablet 7" e 10" (opcional) | 9:16 ou 16:9 | podem ser as mesmas do celular |
| Banner do Android TV | PNG 1280×720 | `assets/store/tv-banner.png` |
| Capturas do Android TV | 16:9, 1280×720 ou maior | `assets/store/tv-01.png` … `tv-04.png` (1920×1080) |

Todas as imagens usam **conteúdo de demonstração criado para o projeto**: títulos inventados, capas desenhadas por código e vídeos gerados pelo ffmpeg. Não há marcas, canais, filmes ou logos de terceiros.

### Categorias e contato (Configurações da loja)

| Campo | Valor |
|---|---|
| Categoria | Players e editores de vídeo |
| Tags (escolha até 5 na lista do Console) | Player de vídeo, Streaming de vídeo, Mídia, Entretenimento |
| E-mail de contato | `contato@almsolutions.com.br` |
| Site | ⚠ PREENCHER: endereço onde o site for publicado |
| Telefone | deixe em branco (opcional) |

---

## 3. Conteúdo do app (Política → Conteúdo do app)

### Política de Privacidade

```
⚠ PREENCHER: https://SEU-SITE/privacidade.html
```

### Acesso ao app

Marque **"Todas as funcionalidades estão disponíveis sem restrições de acesso"** e, mesmo assim, adicione as instruções abaixo (o app vem vazio e o revisor precisa de conteúdo para testar):

```
O MasterPlay é um player e vem vazio. Para testar com conteúdo de demonstração (vídeos, capas e programação criados por nós, sem direitos de terceiros):

1. Abra o app. A primeira tela é "Adicione sua primeira fonte".
2. Escolha "Lista M3U (URL)".
3. Cole o endereço: https://SEU-SITE/demo/lista.m3u
4. Toque em "Testar" e depois em "Salvar".

A lista traz 4 transmissões de demonstração com guia de programação, 8 filmes e 4 séries. Não é preciso login.
```

> ⚠ Troque `https://SEU-SITE` pelo endereço do site em todos os campos.

### Anúncios

**Não, meu app não contém anúncios.**

### Classificação do conteúdo (questionário IARC)

| Pergunta | Resposta |
|---|---|
| E-mail para contato da classificação | `contato@almsolutions.com.br` |
| Categoria | Todos os outros tipos de app (player de mídia) |
| Violência, medo, sexualidade, linguagem imprópria, drogas, apostas | Não (o app não traz conteúdo próprio) |
| O app permite interação ou troca de conteúdo entre usuários? | Não |
| O app compartilha a localização do usuário? | Não |
| Compras digitais? | Não |
| O app dá acesso a conteúdo não filtrado da internet (ex.: navegador, players de streams escolhidos pelo usuário)? | **Sim**, responda com sinceridade: o usuário pode abrir qualquer lista ou servidor |

> Responder "Sim" na última pergunta costuma elevar a classificação (ex.: 16 ou 18 anos). É o esperado para um player e evita problemas depois.

### Público-alvo

| Campo | Valor |
|---|---|
| Faixas etárias | **18 anos ou mais** |
| O app pode atrair crianças sem querer? | Não |

> Escolher só 18+ deixa o app fora da política "Projetado para famílias", que não combina com um player de fontes livres. O perfil infantil continua disponível dentro do app.

### Segurança dos dados

| Pergunta | Resposta |
|---|---|
| O app coleta ou compartilha algum dos tipos de dados exigidos? | **Não** |
| Os dados são criptografados em trânsito? | (só aparece se marcar "Sim" acima) |
| Os usuários podem pedir a exclusão dos dados? | (só aparece se marcar "Sim" acima) |

Justificativa (para você; o Console não pede):

- O app não tem servidor próprio, SDK de análise, de anúncios nem de relatório de erros. Nada é enviado ao desenvolvedor.
- O que fica no aparelho (fontes, perfis, histórico, PIN cifrado) é "acesso somente no dispositivo", que o Google não conta como coleta.
- O usuário e a senha só vão para o servidor que o próprio usuário digitou, por ação dele.
- As buscas de sinopse e legendas enviam apenas o nome do título, não dados do usuário.
- O MasterPlay Server opcional é do próprio usuário, na rede dele.

> Se preferir ser mais conservador, dá para declarar "Sim" para **Informações do app e desempenho → Nenhum** e **Atividade no app → Histórico de apps**, explicando que ficam no aparelho/servidor do usuário. A resposta "Não" é a que corresponde ao app hoje.

### ID de publicidade

**Não**, o app não usa o ID de publicidade.

### Outras declarações

| Declaração | Resposta |
|---|---|
| App de notícias | Não |
| App de saúde | Não |
| Recursos financeiros | Nenhum |
| App governamental | Não |
| Serviço em primeiro plano / alarmes exatos | Não usa |
| Permissão de notificações | Lembretes de programas (opcional) |

---

## 4. Versão de produção

### Países

Brasil (e, se quiser, Portugal e os demais países de língua portuguesa).

### Formatos

- Celular e tablet: sim
- **Android TV**: em *Configurações avançadas → Formatos → Android TV*, adicione o formato. O Google revisa à parte (qualidade para TV) e exige o banner e as capturas de TV acima.

### Notas da versão (pt-BR, máx. 500 caracteres)

```
Primeira versão do MasterPlay!
• Listas M3U/M3U8 e servidores de mídia em um catálogo só
• Guia de programação (XMLTV) com lembretes
• Perfis, perfil infantil e controle parental com PIN
• Continue Assistindo, favoritos e listas
• Modo mosaico com até 4 vídeos
• Interface para Android TV
```

---

## 5. Antes de enviar (checklist)

- [ ] Publicar o site e trocar `SEU-SITE` nos textos acima
- [ ] Gerar a lista de demonstração com o endereço final: `python3 scripts/gen_demo.py --base https://SEU-SITE/demo`
- [ ] Testar a lista de demonstração no app instalado da loja (teste interno)
- [ ] Conta de desenvolvedor pessoal criada depois de nov/2023: rodar o **teste fechado com 12 testadores por 14 dias** antes de pedir a produção (confira a regra atual no Console)
- [ ] Enviar o `.aab` primeiro em **Teste interno**, conferir, e só depois promover

## 6. Boas práticas para não ter problema

- Não usar as palavras "IPTV", "Xtream", nomes de canais ou de provedores no título, na descrição, nas imagens nem nas respostas a avaliações.
- Nunca indicar onde conseguir listas, nem divulgar o app junto com revendedores.
- Não usar imagens de filmes, séries ou canais reais nas imagens da loja.
- Manter o aviso "o app não fornece conteúdo" no app, no site e na descrição.
