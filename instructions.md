# ResuMatch - Project Instructions & Tech Stack

## 1. Project Overview
**ResuMatch** is an AI-powered SaaS application that automates job hunting. Users input a master resume, paste a job URL, and the system uses an Agentic AI backend to scrape the job description, analyze the fit, tailor the resume, write a cover letter, and export clean PDFs.

## 2. Architecture Flow
1. **Frontend (React)**: User enters master resume data and job URLs.
2. **Auth**: Supabase authenticates the user and issues a JWT.
3. **Backend (FastAPI)**: Receives the request, verifies JWT, triggers the AI Agent.
4. **AI Agent (LangGraph)**: Scrapes URL -> Analyzes fit -> Tailors Resume -> Writes Cover Letter.
5. **Database (MySQL)**: Saves user profile, master resume, and application history via ORM.
6. **PDF Export**: WeasyPrint converts AI output to formatted PDF.
7. **Frontend**: Displays insights, match scores, and download links.

---

## 3. Tech Stack Breakdown

### Frontend (User Interface)
*   **Framework:** Next.js (React) - *Provides routing, SSR, and API routes out of the box.*
*   **Design System & Aesthetics** - GEMINI.md rules apply here. The UI must follow the "Cinematic Landing Page Builder" aesthetic defined in GEMINI.md (e.g., Organic Tech, Midnight Luxe, etc.). Use GSAP for animations, specific typography pairings, and the "digital instrument" feel for the landing page and dashboard.
*   **Styling:** Tailwind CSS - *For fast, utility-first UI development.*
*   **State Management:** React Query (TanStack Query) - *For fetching and caching backend data.*
*   **UI Components:** Shadcn UI or Material-UI (MUI) - *Pre-built accessible components (forms, buttons, modals).*
*   **Hosting:** Vercel (Hobby Tier - Free) - *Seamless Next.js deployment.*

### Backend (API & Business Logic)
*   **Framework:** FastAPI (Python) - *Blazing fast, async support, auto-generates API docs.*
*   **Server:** Uvicorn - *Standard ASGI server for FastAPI.*
*   **Hosting:** Render or Railway (Free Tier) - *Hosts the Python backend.*

### Database & ORM
*   **Database:** MySQL (8.0+) - *Relational database for users, resumes, and history.*
*   **Hosting:** Aiven or TiDB (Free Tier) - *Managed MySQL hosting.*
*   **ORM (Object-Relational Mapper):** SQLAlchemy (Python) - *Translates Python classes into MySQL tables. Prevents SQL injection.*
*   **Database Driver:** PyMySQL - *The engine SQLAlchemy uses to connect to MySQL.*
*   **Migrations:** Alembic - *For updating database schemas without losing data.*

### Authentication (Security)
*   **Service:** Supabase Auth - *Handles secure login, hashing, and JWT generation.*
*   **Integration:** Frontend uses Supabase's React client. Backend verifies the Supabase JWT. We store the `user_id` (from Supabase) as a foreign key in our MySQL `Users` table.

### AI & Agent Layer
*   **Orchestration:** LangGraph (Python) - *Manages the multi-step stateful agent workflow.*
*   **LLM (Large Language Model):** To be decided (TBD) - *Will evaluate options (e.g., Claude, OpenAI, Gemini) based on cost, speed, and formatting capabilities.*
*   **LLM Integration:** LangChain (Python) - *Standard interface to connect to the chosen LLM.*
*   **Web Scraping:** Firecrawl API - *Bypasses bot protection, returns clean Markdown of job descriptions.*

### PDF Generation
*   **Library:** WeasyPrint (Python) - *Takes HTML/CSS strings and converts them to pixel-perfect, ATS-friendly PDFs.*

---

## 4. Database Schema (MySQL via SQLAlchemy)

**Table: `users`**
*   `id` (String, Primary Key) - *From Supabase Auth*
*   `email` (String, Unique)
*   `created_at` (DateTime)

**Table: `master_resumes`** (1-to-1 with User)
*   `id` (Integer, Primary Key)
*   `user_id` (String, Foreign Key -> users.id)
*   `profile_pic_url` (String)
*   `full_name` (String)
*   `social_links` (JSON) - *LinkedIn, GitHub, etc.*
*   `professional_summary` (Text)

**Table: `resume_components`** (1-to-Many with Master Resume)
*   `id` (Integer, Primary Key)
*   `resume_id` (Integer, Foreign Key -> master_resumes.id)
*   `component_type` (String) - *Experience, Education, Skill, Project*
*   `content` (JSON) - *Stores titles, dates, bullet points dynamically*

**Table: `job_applications`** (1-to-Many with User - History)
*   `id` (Integer, Primary Key)
*   `user_id` (String, Foreign Key -> users.id)
*   `job_url` (String)
*   `company_name` (String)
*   `job_title` (String)
*   `match_score` (Integer)
*   `missing_requirements` (JSON)
*   `tailored_resume_text` (JSON)
*   `cover_letter_text` (Text)
*   `created_at` (DateTime)

---

## 5. Development Phases

### Phase 1: Foundation (Week 1)
- [ ] Initialize Next.js frontend.
- [ ] Initialize FastAPI backend.
- [ ] Set up MySQL database and connect via SQLAlchemy.
- [ ] Implement Auth (Supabase).

### Phase 2: Core UI & Database (Week 2)
- [ ] Build Master Resume form UI in React.
- [ ] Create SQLAlchemy models and run Alembic migrations.
- [ ] Connect frontend forms to FastAPI to save Master Resume to MySQL.

### Phase 3: The LangGraph Agent (Week 3)
- [ ] Set up Firecrawl API for URL scraping.
- [ ] Build LangGraph Node 1: Scrape JD.
- [ ] Build LangGraph Node 2: Analyze JD vs Master Resume (Generate match score & missing skills).
- [ ] Build LangGraph Node 3: Tailor Resume (JSON output).
- [ ] Build LangGraph Node 4: Write Cover Letter.

### Phase 4: Output & History (Week 4)
- [ ] Implement WeasyPrint to convert tailored resume to PDF.
- [ ] Build the "History" dashboard in React.
- [ ] Save generated applications to the `job_applications` table.
- [ ] Final styling and testing.