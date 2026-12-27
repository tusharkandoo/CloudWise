# CloudWise — Submission Details

- **Student Name:** Tushar Kandoo
- **University Roll Number:** `2500320101247`
- **Problem Statement:** Problem 2 — CloudWise: A Service-Model and Cost Advisor
- **Submission Status:** Ready (only the Demo Video link remains for you to record and add)

---

## 1. Deployed Frontend URL

- **URL:** `https://cloudwise-ashy.vercel.app`
- **Status:** Verified (`HTTP 200`, publicly accessible, renders CloudWise dashboard)

## 2. Backend `/health` Endpoint URL

- **URL:** `https://cloudwise-ashy.vercel.app/health`
- **Expected JSON Structure:**
  ```json
  {
    "status": "ok",
    "roll_no": "2500320101247",
    "problem": 2,
    "commit": "<actual-deployed-7-char-git-sha>"
  }
  ```
- **Verification:** Returns `HTTP 200`, `roll_no` from production `ROLL_NUMBER` environment variable, `problem: 2` (integer), and `commit` from Vercel's `VERCEL_GIT_COMMIT_SHA`.

## 3. Public GitHub Repository URL

- **URL:** `https://github.com/tusharkandoo/CloudWise`
- **Visibility:** Public
- **Owner:** `tusharkandoo`
- **Branch:** `main`
- **Status:** Verified publicly accessible; complete source code, unit tests, SQL schema, README, and architecture diagrams pushed with preserved commit history.

## 4. Demo Video Link (2–3 minutes)

`[ADD YOUR DEMO VIDEO LINK HERE]`

*(Pending — record and upload your 2–3 minute demo video to YouTube (unlisted) or Google Drive and replace the placeholder above.)*

## 5. Architecture Diagram Link (PNG or PDF)

- **PNG (GitHub):** `https://github.com/tusharkandoo/CloudWise/blob/main/docs/architecture-diagram.png`
- **PDF (GitHub):** `https://github.com/tusharkandoo/CloudWise/blob/main/docs/architecture-diagram.pdf`
- **Raw PNG:** `https://raw.githubusercontent.com/tusharkandoo/CloudWise/main/docs/architecture-diagram.png`
- **Raw PDF:** `https://raw.githubusercontent.com/tusharkandoo/CloudWise/main/docs/architecture-diagram.pdf`
- **Status:** Verified publicly accessible (`HTTP 200`). Covers Client, Frontend Layer, Backend Layer (Validation, Advisor, Cost, Scaling engines, `cloudConfig.ts`), Database Layer (Supabase PostgreSQL), Source Control & CI/CD (GitHub + Vercel), and Optional External AI (Hugging Face Inference API + local NLP fallback).

## 6. Cloud Services Used for Each Layer

Frontend:
- Technology: Next.js 15, React 19, TypeScript, Tailwind CSS, Recharts, jsPDF
- Cloud platform: Vercel (Hobby Free Tier)
- Hosting model: PaaS (Global Edge CDN + static/SSR web hosting)

Backend:
- Technology: Next.js App Router REST API Route Handlers (TypeScript, Node.js runtime)
- Cloud platform: Vercel (Hobby Free Tier)
- Hosting model: PaaS / FaaS (Stateless Serverless Functions)

Database and storage:
- Technology: PostgreSQL (`@supabase/supabase-js`, JSONB scenario storage with RLS)
- Cloud platform: Supabase (Free Tier)
- Hosting model: DBaaS / PaaS (Managed Cloud PostgreSQL)

Source control and CI/CD:
- Technology: Git, Vercel CLI / Vercel GitHub App integration
- Platform: GitHub (Public Repository, Free) & Vercel (Hobby Free Tier)

*(Optional external API: Hugging Face Inference API via `HUGGINGFACE_API_KEY`; not required because the deterministic local NLP fallback in `src/lib/aiWorkloadParser.ts` is active by default.)*

## 7. Test Login for Evaluators

Authentication is not required. Evaluators can access the application directly using the public deployment URL (`https://cloudwise-ashy.vercel.app`).

## 8. AI Tools Used and What For

- **Antigravity AI coding assistant:** Assisted with codebase inspection, configuration troubleshooting (fixing `ROLL_NUMBER` and malformed `NEXT_PUBLIC_SUPABASE_URL` trailing path), regenerating the PNG/PDF architecture diagrams (`scripts/generate-architecture-diagram.py`), running test/build verification, publishing to GitHub, deploying to Vercel, and updating documentation. Earlier project scaffolding (Next.js components, TypeScript calculation engines, and unit tests) was also assisted by AI coding tools.

---

## Final Verification Checklist

- [x] Application deployed successfully on Vercel (`https://cloudwise-ashy.vercel.app`)
- [x] Frontend URL works publicly (`HTTP 200`)
- [x] Backend `/health` endpoint works publicly (`HTTP 200`)
- [x] `/health` returns `roll_no: "2500320101247"`
- [x] `/health` returns `problem: 2` (integer)
- [x] `/health` returns valid Git commit hash matching deployed `HEAD`
- [x] GitHub repository is public under `tusharkandoo/CloudWise`
- [x] Commits for new work are attributed to `tusharkandoo <tusharkandoo@gmail.com>`
- [x] No secrets (`.env.local`, API keys) committed to GitHub
- [x] Architecture diagrams (`docs/architecture-diagram.png` & `.pdf`) generated, verified, and publicly accessible
- [x] `README.md` updated with accurate links, setup, API docs, and testing instructions
- [x] Core application features & API routes tested (unit tests, TypeScript check, production build, live endpoint smoke tests, Supabase CRUD check)
- [x] Evaluator access instructions prepared (no auth required)
- [x] Submission form answers prepared
- [ ] Demo video link *(pending — user to record and add)*
- [ ] *(Optional post-submission convenience)* Install the Vercel GitHub App at `https://github.com/apps/vercel` and run `vercel git connect` to enable automatic CI/CD deploys on future `git push` commands.
