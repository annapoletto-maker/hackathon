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

```
## Arquitetura

mermaid
flowchart LR
    U["Usuário no WhatsApp"] -->|"mensagem"| T["Twilio WhatsApp API"]
    T -->|"webhook POST"| B["Bot Flask no Render"]
    B -->|"lê e grava relatos"| D[("Supabase")]
    B -->|"consulta"| A["CEMADEN, Open-Meteo e INPE"]
    B -->|"resposta + link"| T
    T -->|"resposta"| U
    B -.->|"encaminha para"| S["Site informativo"]
    D --> M["Mapa React + Leaflet"]
```
