# Corporate Tool Template

Template base para ferramentas corporativas leves com desenvolvimento assistido por IA.

## Stack
- **Frontend:** React + Vite + TypeScript + Tailwind + shadcn/ui
- **Backend:** Python + FastAPI + SQLModel
- **Auth:** Clerk
- **Deploy:** Vercel + Railway

---

## 🚀 Início Rápido

### 1. Clone o template
```bash
npx degit seu-usuario/corporate-tool-template meu-projeto
cd meu-projeto
```

### 2. Configure o Frontend
```bash
cd frontend
cp .env.example .env
# Edite .env com suas chaves do Clerk
npm install
npm run dev
```

### 3. Configure o Backend
```bash
cd backend
cp .env.example .env
# Edite .env com suas configurações
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### 4. Acesse
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Docs da API: http://localhost:8000/docs

---

## 📦 Adicionar componente shadcn
```bash
cd frontend
npx shadcn@latest add <componente>
# Exemplos: dialog, table, select, toast, badge
```

## 🧪 Rodar testes
```bash
# Backend
cd backend && pytest

# Frontend
cd frontend && npm test
```

---

## 🤖 Desenvolvimento com IA
Leia o arquivo `CLAUDE.md` na raiz — ele instrui o Claude Code sobre
convenções do projeto para geração de código consistente.
