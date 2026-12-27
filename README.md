# CloudWise — Intelligent Cloud Architecture & Cost Advisor

## 1. Project Overview

- **Project Name:** CloudWise
- **Student Name:** `Tushar Kandoo`
- **University Roll Number:** `2500320101247`
- **Problem Chosen:** Problem 2 — CloudWise: A Service-Model and Cost Advisor
- **Summary:** Intelligent cloud service-model advisor, 5-option cost comparator, and 24-hour auto-scaling simulator for startups.

---

## 2. System Parameters

All official ABES Cloud parameters and rate card values are stored in a single central configuration file:

- **Config File:** [`src/config/cloudConfig.ts`](src/config/cloudConfig.ts)

| Parameter | Official Value |
| --- | --- |
| Target Utilization | `70%` (`0.7`) per instance |
| Minimum Instances | `1` at every hour |
| Scale-Up Delay | `1 hour` (newly required instances serve traffic from the next hour) |
| Billing Month | `720 hours` (30 days × 24 hours) |
| Instance Formula | `max(1, ceil(requestsPerSecond / (instanceCapacity * 0.70)))` |
| IaaS VM Small | 2 vCPU, 4 GB RAM — `₹4/hour`, `100 req/s` |
| IaaS VM Medium | 4 vCPU, 8 GB RAM — `₹8/hour`, `200 req/s` |
| IaaS VM Large | 8 vCPU, 16 GB RAM — `₹16/hour`, `400 req/s` |
| Reserved IaaS | `40%` discount on applicable VM price, charged for all `720 hours` |
| PaaS App Instance | `₹6/hour` per instance, `150 req/s`, scales 1 instance at a time |
| SaaS Subscription | `₹150/user/month`, unlimited request capacity |
| On-Premise Server | `₹2,40,000` one-time over `36 months` + `₹3,000/month` upkeep, `400 req/s` |
| Storage | `₹2/GB-month` |
| Data Transfer Out | `₹5/GB` |

---

## 3. Technical Architecture

- **Architecture Diagram:** [`docs/architecture-diagram.png`](docs/architecture-diagram.png) | [`docs/architecture-diagram.pdf`](docs/architecture-diagram.pdf)

![CloudWise System Architecture Diagram](docs/architecture-diagram.png)

| Layer | Technology & Platform | Deployment Location | Service Model | Why Selected |
| --- | --- | --- | --- | --- |
| **Frontend (UI)** | Next.js (React, TypeScript, Tailwind CSS, Recharts) | Vercel Hobby | **PaaS** | Zero-config deployments, global edge CDN, and seamless React integration. |
| **Backend (API)** | Next.js App Router Route Handlers (TypeScript) | Vercel Serverless Functions | **PaaS / FaaS** | Stateless, scales to zero when idle, and shares TypeScript types/engines with the UI. |
| **Database** | PostgreSQL via `@supabase/supabase-js` | Supabase Free Tier | **DBaaS / PaaS** | Managed PostgreSQL with JSONB support for persisting scenarios and shareable `/scenario/[id]` links. |
| **Source Control** | Git & GitHub | GitHub Public Repo | **SaaS** | Version control and automatic CI/CD previews on Vercel. |

---

## 4. Proof of Zero Cost

- **Vercel Hobby Plan:** Free tier (100 GB bandwidth, 100 GB-hours serverless functions).
- **Supabase Free Plan:** Free tier (500 MB PostgreSQL database, 2 free projects).
- **GitHub Free:** Public repository hosting.
- **Zero-Cost Declaration:** No credit or debit card was entered on any platform, and no paid or pay-as-you-go plan was started.

---

## 5. Scaling to 800 Users

- **What would happen if 800 students use CloudWise simultaneously:**
  - **What fails first:** Synchronous database writes/reads (`POST /api/scenarios` and `GET /api/scenarios`) against Supabase Free Tier's connection pool and compute limits would experience increased latency or connection queuing before the static frontend or stateless `/api/estimate` route saturates.
  - **Current capacity:** Pure calculation endpoints (`/api/estimate`, `/health`) are completely stateless and run in memory per serverless invocation, easily handling bursty student traffic within Vercel Hobby limits.
  - **How elasticity handles it:** Vercel Serverless Functions automatically spin up concurrent function instances on demand to serve all 800 users without manual VM provisioning, while scaling back to zero when idle. Adding connection pooling (Supabase PgBouncer) and short-lived caching on scenario lists prevents database bottlenecks.

---

## 6. Setup and API

### Local Setup

```bash
git clone https://github.com/tusharkandoo/CloudWise.git
cd CloudWise
npm install
cp .env.example .env.local
# Fill in NEXT_PUBLIC_SUPABASE_URL, NEXT_PUBLIC_SUPABASE_ANON_KEY, and ROLL_NUMBER
# Run supabase/schema.sql in your Supabase SQL Editor
npm run dev
```

### Environment Variables (`.env.example`)

- `NEXT_PUBLIC_SUPABASE_URL` — Your Supabase project URL
- `NEXT_PUBLIC_SUPABASE_ANON_KEY` — Your Supabase public anon key
- `ROLL_NUMBER` — Your university roll number returned by `GET /health`
- `HUGGINGFACE_API_KEY` — Optional free Hugging Face token for the AI Workload Assistant (deterministic local NLP fallback works even without this key)

### REST API Endpoints

1. **`GET /health`**
   Returns service health, roll number, problem number (`2`), and current Git commit hash:
   ```json
   {
     "status": "ok",
     "roll_no": "2500320101247",
     "problem": 2,
     "commit": "<deployed-git-commit-sha>"
   }
   ```
2. **`POST /api/estimate`**
   Accepts a `WorkloadInput` JSON payload, validates all fields, and returns `recommendation`, `costComparison` (5 options + Mixed IaaS + Break-Even), and `scalingSimulation`.
3. **`GET /api/scenarios` & `POST /api/scenarios`**
   Lists all saved scenarios or validates and persists a new scenario to Supabase PostgreSQL.
4. **`GET /api/scenarios/[id]` & `DELETE /api/scenarios/[id]`**
   Retrieves or deletes a saved scenario by UUID (powers shareable `/scenario/[id]` URLs).
5. **`POST /api/parse-workload`**
   Parses plain-English workload descriptions into structured `WorkloadInput` JSON.

### Testing

```bash
npm test
npx tsc --noEmit
npm run build
```

All unit test suites cover `costEngine.ts`, `recommendationEngine.ts`, and `scalingEngine.ts` (3 test files, 9 tests passing via Vitest).

---

## 7. Important Links

- **Live Frontend URL:** `https://cloudwise-ashy.vercel.app`
- **Backend `/health` URL:** `https://cloudwise-ashy.vercel.app/health`
- **GitHub Repository:** `https://github.com/tusharkandoo/CloudWise`
- **Architecture Diagram:** [`docs/architecture-diagram.png`](https://github.com/tusharkandoo/CloudWise/blob/main/docs/architecture-diagram.png) | [`docs/architecture-diagram.pdf`](https://github.com/tusharkandoo/CloudWise/blob/main/docs/architecture-diagram.pdf)
- **Demo Video (2–3 min):** `[ADD YOUR DEMO VIDEO LINK HERE]`

---

## 8. Evaluator Access

Authentication is not required. Evaluators can access the application directly using the public deployment URL (`https://cloudwise-ashy.vercel.app`).

---

## 9. Declaration

This project is my own individual work created for the ABES Cloud Hackathon 2026 (Fundamental Cloud Computing, 25VA302), and I can explain every file, formula, and architectural decision.

- **AI Tools Used:** Antigravity AI coding assistant (used for inspecting and verifying the codebase, fixing `.env.local` configuration issues, regenerating PNG/PDF architecture diagrams, running test/build checks, publishing to GitHub, deploying to Vercel, and updating documentation). Previously scaffolded components, calculation engines, and unit tests were also assisted with AI tooling.
