# 🌊 Rota Segura

**Logística de socorro e prevenção de enchentes para o Brasil e América Latina.**

> *Antes da chuva. Durante a enchente. Depois do desastre.*

---

## O Problema

Enchentes matam, destroem e empobrecem milhões na América Latina todo ano. Quando a água sobe, quem precisa de ajuda não sabe pedir — e quem quer ajudar não sabe por onde passar.

---

## A Solução

Um bot no WhatsApp que:

- Recebe relatos de ruas alagadas e bueiros entupidos
- Calcula o índice de risco do bairro em tempo real
- Traça a rota seca mais rápida para quem leva socorro
- Registra pedidos de água, comida e remédio
- Envia alertas 48h antes da chuva forte

Além do bot, o projeto tem um **site informativo** (`index.html`) para onde o bot encaminha o usuário com orientações mais completas.

---

## Três Momentos

| Momento | O que faz |
|---------|-----------|
| **Antes** | Moradores reportam bueiros, áreas de risco, falta de mata |
| **Durante** | Rota seca, pedidos de ajuda, índice de risco ao vivo |
| **Depois** | Mapa de danos, prioridades para reconstrução |

---

## Arquitetura

```mermaid
flowchart LR
    U[👤 Usuário no WhatsApp] -->|mensagem| T[Twilio WhatsApp API]
    T -->|webhook POST| B[Bot Flask no Render]
    B -->|lê e grava relatos| D[(Supabase)]
    B -->|consulta| A[CEMADEN / Open-Meteo / INPE]
    B -->|resposta + link| T
    T --> U
    B -.->|encaminha para| S[Site informativo]
    D --> M[Mapa React + Leaflet]
```

**Onde cada peça está conectada:**

| Peça | Conecta com | Como |
|------|-------------|------|
| **WhatsApp (usuário)** | Twilio | O usuário manda mensagem para o número do bot |
| **Twilio** | Bot (Flask) | Webhook HTTP POST para a URL pública do bot |
| **Bot (Flask)** | Supabase | Biblioteca `supabase` com URL e chave do projeto |
| **Bot (Flask)** | CEMADEN, Open-Meteo, INPE | Requisições HTTP (`requests`) às APIs de dados abertos |
| **Bot (Flask)** | Site informativo | Envia o link do site nas respostas |
| **Mapa (React + Leaflet)** | Supabase | Lê os relatos e desenha no mapa |
| **Render** | Hospeda o bot (e o site) | Deploy automático a cada push no GitHub |

---

## Como o bot funciona

1. O usuário manda uma mensagem (ex.: `ajuda`, `bueiro`, `alerta`) para o número de WhatsApp.
2. O Twilio recebe a mensagem e faz um `POST` na rota do bot (`/whatsapp`).
3. O Flask lê o texto (`Body`) e o número de quem enviou (`From`).
4. O bot decide a resposta, consulta ou grava dados no Supabase e busca clima nas APIs abertas.
5. O bot devolve a resposta em formato TwiML e o Twilio entrega ao usuário.

### Comandos

| Mensagem | O que o bot faz |
|----------|-----------------|
| `ajuda` | Registra pedido de água, comida ou remédio |
| `bueiro` | Registra bueiro entupido ou rua alagada |
| `alerta` | Mostra o risco do bairro e ativa avisos de chuva forte |

---

## Pré-requisitos

- Python 3.10 ou superior
- Conta no [Twilio](https://www.twilio.com) (o sandbox de WhatsApp é gratuito para testes)
- Conta no [Supabase](https://supabase.com)
- Conta no [Render](https://render.com)
- [ngrok](https://ngrok.com) para testar localmente (opcional)

---

## Como montar passo a passo

### 1. Clonar o projeto

```bash
git clone https://github.com/SEU-USUARIO/rota-segura.git
cd rota-segura
```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

Conteúdo sugerido do `requirements.txt`:

```
flask
twilio
supabase
requests
gunicorn
python-dotenv
```

### 3. Criar o banco no Supabase

1. Crie um projeto no Supabase.
2. Abra o **SQL Editor** e rode:

```sql
create table relatos (
  id bigint generated always as identity primary key,
  tipo text not null,            -- 'bueiro', 'alagamento', 'area_risco'
  descricao text,
  bairro text,
  latitude double precision,
  longitude double precision,
  telefone text,
  criado_em timestamptz default now()
);

create table pedidos (
  id bigint generated always as identity primary key,
  item text not null,            -- 'agua', 'comida', 'remedio'
  bairro text,
  latitude double precision,
  longitude double precision,
  telefone text,
  atendido boolean default false,
  criado_em timestamptz default now()
);
```

3. Em **Project Settings → API**, copie a `Project URL` e a chave `anon` ou `service_role`.

### 4. Configurar as variáveis de ambiente

Crie um arquivo `.env` na raiz (**nunca** suba este arquivo para o GitHub):

```env
TWILIO_ACCOUNT_SID=seu_account_sid
TWILIO_AUTH_TOKEN=seu_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
SUPABASE_URL=https://seu-projeto.supabase.co
SUPABASE_KEY=sua_chave
SITE_URL=https://seu-site.onrender.com
```

Adicione o `.env` ao `.gitignore`:

```
.env
__pycache__/
```

> Os nomes das variáveis devem ser os mesmos usados no `main.py`.

### 5. Conectar o WhatsApp (Twilio)

1. No console do Twilio, vá em **Messaging → Try it out → Send a WhatsApp message**.
2. Siga a instrução do sandbox: envie a mensagem `join <código-do-sandbox>` do seu WhatsApp para o número do sandbox.
3. Em **Sandbox settings**, no campo **"When a message comes in"**, coloque a URL do bot com método `POST`:

```
https://SEU-BOT.onrender.com/whatsapp
```

4. Salve.

> No sandbox, cada pessoa precisa enviar o código `join` antes de conversar com o bot. Para uso público, é preciso solicitar um número oficial de WhatsApp Business no Twilio.

### 6. Rodar localmente

```bash
python main.py
```

Para o Twilio alcançar o seu computador, abra um túnel em outro terminal:

```bash
ngrok http 5000
```

Copie a URL `https://xxxx.ngrok-free.app` e use no campo de webhook do Twilio (`/whatsapp` no final) enquanto estiver testando.

### 7. Publicar no Render

1. Suba o código para o GitHub.
2. No Render: **New → Web Service** e conecte o repositório.
3. Configure:

| Campo | Valor |
|-------|-------|
| Runtime | Python 3 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn main:app` |

4. Em **Environment**, cadastre as mesmas variáveis do `.env`.
5. Clique em **Deploy** e copie a URL pública gerada.
6. Volte ao Twilio e atualize o webhook com essa URL.

> No plano gratuito do Render o serviço "dorme" após alguns minutos sem uso, e a primeira mensagem pode demorar para ser respondida.

### 8. Publicar o site informativo

O `index.html` é estático e pode ser publicado como **Static Site** no Render (ou GitHub Pages). Depois de publicado:

1. Copie a URL do site.
2. Coloque em `SITE_URL` para o bot enviar o link nas respostas.
3. No `index.html`, confira se o link `https://wa.me/NUMERO` aponta para o número do bot.

---

## Site Informativo

Página simples (HTML + CSS, sem dependências) que complementa o bot com:

- **Botão direto para o WhatsApp** do bot
- **Barômetro de risco** da região: nível do rio, chuva prevista e cobertura vegetal
- **O que fazer antes da chuva** (reserva de água e comida, rota de fuga, bueiros, vegetação)
- **O que fazer durante a enchente** (não entrar na água, desligar a energia, abrigo)
- **Por que a enchente acontece**: cadeia de causas, do clima ao desastre
- **Números úteis**: Defesa Civil (199), Bombeiros (193), SAMU (192) e Polícia Militar (190)

> ⚠️ **Nota:** no protótipo, os dados do barômetro são simulados. A versão final deve consumir CEMADEN e Open-Meteo.

---

## Fontes de dados abertos

| Fonte | Para que serve |
|-------|----------------|
| [CEMADEN](https://www.cemaden.gov.br) | Alertas de desastres naturais e níveis de rios |
| [Open-Meteo](https://open-meteo.com) | Previsão de chuva (API gratuita, sem chave) |
| [INPE](https://www.inpe.br) | Dados de cobertura vegetal e monitoramento |

---

## ODS Relacionados

- 🌍 **ODS 13** — Ação contra a mudança do clima
- 🏙️ **ODS 11** — Cidades sustentáveis
- 🤝 **ODS 17** — Parcerias para os objetivos
- ❤️ **ODS 3** — Saúde e bem-estar
- 💧 **ODS 6** — Água limpa e saneamento
- 🍽️ **ODS 2** — Fome zero
- ⚖️ **ODS 10** — Redução das desigualdades

---

## Stack

| Parte | Tecnologia |
|-------|------------|
| Bot | Python + Flask + Twilio |
| Dados abertos | CEMADEN, Open-Meteo, INPE |
| Banco | Supabase |
| Mapa | React + Leaflet |
| Site informativo | HTML + CSS |
| Deploy | Render |

---

## Arquivos

```
├── main.py             # Bot Flask (webhook do WhatsApp)
├── requirements.txt    # Dependências Python
├── index.html          # Site informativo
├── .env.example        # Modelo das variáveis de ambiente
└── README.md
```

---

## Roadmap

- [ ] Conectar o barômetro do site aos dados reais (CEMADEN e Open-Meteo)
- [ ] Mapa de relatos ao vivo com React + Leaflet
- [ ] Alertas automáticos 48h antes da chuva forte
- [ ] Rota seca calculada a partir dos pontos alagados
- [ ] Número oficial de WhatsApp Business (sair do sandbox)

## Demonstração

## Demonstração

![Conversa de exemplo com o bot Rota Segura no WhatsApp](whatsapp-demo.png)

---

## Licença

Defina a licença do projeto (ex.: MIT).
