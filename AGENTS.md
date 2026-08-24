# AGENTS.md

**CRITICAL RULE:** Before writing any code, making architectural decisions, or creating new files, you **MUST** read the `instructions.md` file located in the root directory.

The `instructions.md` file contains the absolute source of truth for the ResuMatch project architecture, tech stack, database schema, and development roadmap.

Whenever you are asked to build a feature, refer to the corresponding phase in `instructions.md` to know exactly which tools, frameworks, and patterns to use. Do not hallucinate new libraries or deviate from the stack defined there.

---

```yaml
trigger: always_on
glob:
  # define glob patterns if needed
  # (currently empty)
description: ""
```


## File Roles  

- **`instructions.md`** – The master blueprint. Defines the stack (Next.js, FastAPI, MySQL, Supabase, LangGraph) and the database schema.  
- **`GEMINI.md`** – The Frontend Design System. Defines the UI aesthetic, animations (GSAP), typography, and the “digital instrument” feel.  

### Development Guidelines  

- **Frontend** – Whenever you are building a frontend component or page, **cross‑reference `GEMINI.md`** to apply the correct aesthetic presets, animations, and design tokens.  
- **Backend / Database / AI Agents** – Whenever you are building backend, database, or AI‑agent logic, **follow `instructions.md`** strictly.  

### Constraints  

- **No Hallucinations** – Do not invent libraries or frameworks not specified in the instructions.  
- **Pattern Compliance** – Use **SQLAlchemy** for ORM, **FastAPI** for the backend, and **GSAP** plus **Tailwind** for the frontend as dictated by the design system.  

---  

## 1. Agent Behavior

- **Rule Source of Truth**: Always prioritize `instructions.md` for architectural decisions, tech stack, and project roadmap.
- **Consistency**: Do not introduce conflicting rules or technologies that deviate from the established stack.
- **Validation**: Before executing a plan, verify it aligns with `instructions.md`.

## 2. Code Quality

- **Adherence**: Follow the tech stack and patterns defined in `instructions.md`.
- **No Hallucinations**: Do not invent libraries or frameworks not specified in the instructions.
- **Pattern Compliance**: Use SQLAlchemy for ORM, FastAPI for the backend, Next.js for the frontend, etc., as per the instructions.

## 3. Change Management

- **Update Protocol**: If `instructions.md` needs updates, modify it directly and ensure it remains the single source of truth.
- **Backward Compatibility**: Ensure any changes respect the existing database schema and authentication flow.