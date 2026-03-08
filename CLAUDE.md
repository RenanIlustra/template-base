# CLAUDE.md — Guia de Desenvolvimento Assistido por IA

> Leia este arquivo integralmente antes de gerar qualquer código.
> Este arquivo define convenções, padrões e regras deste projeto.

---

## 🗂️ Stack

| Camada    | Tecnologia                            |
|-----------|---------------------------------------|
| Frontend  | React + Vite + TypeScript             |
| Estilo    | Tailwind CSS + shadcn/ui              |
| Backend   | Python + FastAPI                      |
| Banco     | SQLite (dev) → PostgreSQL (prod)      |
| ORM       | SQLModel                              |
| Auth      | Clerk                                 |
| Deploy    | Vercel (frontend) + Railway (backend) |

---

## 📁 Estrutura

```
/frontend/src
  /components/ui   → componentes shadcn (não editar manualmente)
  /components      → componentes da aplicação
  /pages           → páginas (uma por rota)
  /services        → chamadas à API (api.ts é a base)
  /hooks           → hooks customizados
  /lib             → utilitários (utils.ts)

/backend
  /app
    /routers       → endpoints (só roteamento, sem lógica)
    /models        → modelos SQLModel (tabelas do banco)
    /services      → lógica de negócio
    /schemas       → schemas Pydantic de entrada/saída
    config.py      → configurações via .env
    database.py    → engine e sessão do banco
  main.py          → entrypoint e registro de routers
  tests/           → um arquivo de teste por router
```

---

## ⚙️ Comandos do Projeto

```bash
# Frontend
cd frontend && npm run dev       # desenvolvimento
cd frontend && npm run build     # build produção
cd frontend && npm test          # testes

# Backend
cd backend && uvicorn main:app --reload   # desenvolvimento
cd backend && pytest                      # testes
```

> ⚠️ NUNCA reinstale dependências ou reconfigure Vite/Tailwind/shadcn.
> O ambiente já está configurado. Use `npx shadcn@latest add <componente>` para adicionar componentes.

---

## 🧠 Princípios de Código

**KISS** — Prefira sempre a solução mais simples.
**DRY** — Nunca duplique lógica. Extraia funções reutilizáveis.
**YAGNI** — Implemente SOMENTE o que foi pedido. Nada a mais.
**SRP** — Cada função/arquivo tem uma única responsabilidade.

---

## 🔌 Padrão Backend

```python
# ✅ CERTO: router apenas roteia
@router.post("/itens", status_code=201)
def criar_item(dados: ItemCreate, session: Session = Depends(get_session)):
    return item_service.criar(dados, session)

# ✅ CERTO: service contém a lógica
def criar(dados: ItemCreate, session: Session) -> Item:
    item = Item(**dados.model_dump())
    session.add(item)
    session.commit()
    session.refresh(item)
    return item

# ❌ ERRADO: lógica dentro do router
@router.post("/itens")
def criar_item(dados: ItemCreate, session: Session = Depends(get_session)):
    item = Item(**dados.model_dump())  # lógica aqui = errado
    session.add(item)
    session.commit()
    return item
```

Todo novo router deve ser registrado em `main.py`.

---

## 🖥️ Padrão Frontend

```
Chamada de API  →  services/api.ts
Estado/efeitos  →  hooks/use<Nome>.ts
Renderização    →  components/<Nome>.tsx
```

```typescript
// ✅ CERTO: fetch centralizado no service
export async function getItens(): Promise<Item[]> {
  return api.get<Item[]>('/itens')
}

// ✅ CERTO: estado no hook
export function useItens() {
  const [itens, setItens] = useState<Item[]>([])
  useEffect(() => { getItens().then(setItens) }, [])
  return itens
}

// ❌ ERRADO: fetch direto no componente
export function ListaItens() {
  useEffect(() => {
    fetch('/api/itens').then(...)  // nunca faça isso
  }, [])
}
```

---

## 🧪 Testes

- Backend: `pytest` — arquivo `tests/test_<router>.py` por router
- Frontend: `vitest` — arquivo `<Componente>.test.tsx` por componente
- Todo endpoint novo: mínimo 1 teste de sucesso + 1 teste de erro

---

## 🚫 Proibido

- `any` no TypeScript — sempre tipar
- Lógica de negócio dentro de routers FastAPI
- `fetch()` direto dentro de componentes React
- Funcionalidades não solicitadas (YAGNI)
- `console.log` ou `print` esquecidos em produção
- Erros silenciosos — sempre trate ou propague

---

## ✅ Checklist antes de cada entrega

- [ ] Segue KISS, DRY, YAGNI e SRP
- [ ] Testes escritos e passando
- [ ] Sem logs de debug esquecidos
- [ ] TypeScript sem `any`
- [ ] Novo router registrado em `main.py`
- [ ] Commit com mensagem clara
