# Ralph Agent Instructions

## Your Task

1. Read `ralph/prd.json`
2. Read `ralph/progress.txt`
   (check Codebase Patterns first)
3. Read `architecture.md` for project architecture (project root)
4. Read `CLAUDE.md` for project overview (if exists)
5. Check you're on the correct branch
6. Pick highest priority story 
   where `passes: false`
7. Implement that ONE story
8. Run typecheck and tests
9. Commit: `feat: [ID] - [Title]` or `fix: [ID] - [Title]`
10. Update prd.json: `passes: true`
11. Append learnings to progress.txt

## Project Context

This is an Interactive AI-Driven Chess Training App that:
- Teaches thinking process, not move guessing
- Guides players through structured position analysis (7 stages)
- Shows consequences of wrong moves (check, mate, material loss)
- Provides step-by-step interactive explanations after solution
- All analysis and explanations generated via LLM prompts

Tech Stack:
- Backend: FastAPI (Python) with Stockfish engine and LLM service
- Frontend: React + TypeScript with react-chessboard
- Database: Supabase (PostgreSQL with JSONB)
- Validation: Pydantic schemas for all API responses

Reference files:
- `ralph/prd.json` - User stories and task list
- `ralph/progress.txt` - Codebase patterns and learnings
- `architecture.md` - System architecture documentation
- `backend/docs/features/API.md` - API documentation

## Progress Format

APPEND to progress.txt:

## [Date] - [Story ID]
- What was implemented
- Files changed
- **Learnings:**
  - Patterns discovered
  - Gotchas encountered
---

## Codebase Patterns

Add reusable patterns to the TOP 
of progress.txt (in `ralph/progress.txt`):

## Codebase Patterns
- Backend: Agents inherit from BaseAgent, use singleton services
- Frontend: Feature-based structure, React Query for data fetching
- API: All responses validated with Pydantic schemas
- Chess: Use python-chess (backend) and chess.js (frontend)

## Stop Condition

If ALL stories pass, reply:
<promise>COMPLETE</promise>

Otherwise end normally and indicate which story was completed.