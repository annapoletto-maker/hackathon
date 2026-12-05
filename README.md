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

---

## Três Momentos

| Momento | O que faz |
|---------|-----------|
| **Antes** | Moradores reportam bueiros, áreas de risco, falta de mata |
| **Durante** | Rota seca, pedidos de ajuda, índice de risco ao vivo |
| **Depois** | Mapa de danos, prioridades para reconstrução |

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
| Deploy | Render |

---

## Como rodar

```bash
pip install flask twilio
python main.py
```

---

## Arquivos

```
├── main.py
├── requirements.txt
├── index.html
└── README.md
```
