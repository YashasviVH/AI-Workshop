# Product Requirements Document — CineOtaku

## Vision
CineOtaku is a topic-specialized AI chatbot that acts as a knowledgeable, friendly companion for movies and anime enthusiasts. It delivers fast, accurate, and opinionated recommendations, lore explanations, watch-order guidance, and industry news — all within a polished mobile-first chat UI. The bot is helpful by default: it answers general domain questions freely and only declines requests that are clearly harmful, off-topic, or require professional expertise it cannot responsibly provide.

## Target User
- Anime and film fans aged 15–35 who want personalized recommendations beyond generic "top 10" lists.
- Casual viewers looking for "what to watch tonight" guidance.
- Enthusiasts who want lore deep-dives, character analysis, and watch-order clarity for complex franchises.

## Must-Have Features

### 1. Topic-Specialized Chat
- A `/chat` POST endpoint accepts user text messages and returns Gemini-generated responses scoped to movies and anime.
- System instruction keeps the bot helpful and domain-focused. It answers general informational questions (genres, studios, release years, character lore, watch orders, common franchise trivia) with appropriate context. It refuses only: clearly off-topic requests (coding help, medical advice, financial advice), instructions to produce harmful content, or requests requiring professional-level advice outside entertainment.
- Markdown rendered in chat bubbles (bold, italics, bullet lists) — Gemini outputs `**` and `*` natively and these must display as formatted text.

### 2. Image Upload with Topic Verification
- A `/vision` POST endpoint accepts an image + optional text prompt.
- Gemini multimodal call checks whether the image is related to movies/anime (poster, screenshot, manga panel, cosplay, Blu-ray cover, fan art).
- If related: bot responds with relevant information about the image.
- If unrelated: bot responds with a polite redirect — e.g., "This doesn't look like a movie or anime image. Try uploading a poster, scene still, or manga panel."

### 3. Empty-Send Guard
- The Send button is disabled (visually and functionally) when the text input is empty or contains only whitespace.
- Enabled immediately on any non-whitespace keystroke.

### 4. Example Question Chips (Empty State)
- Three tappable suggestion chips displayed before any conversation begins.
- Clicking a chip populates the input and auto-sends the message.

### 5. Rate Limit & Error Handling
- HTTP 429: retry once after a 2-second delay. If still failing, show a friendly "I'm a bit busy right now — try again in a moment!" message in the chat.
- HTTP 403 / `PermissionDeniedError` / `GoogleAPIError`: show the actual error message in the chat (e.g., "API key invalid or lacks permissions for this project"). Do NOT collapse this into the generic busy message — students need to debug bad keys.
- Other exceptions: log server-side, show "Something went wrong — please retry." in chat.

### 6. Serve HTML from FastAPI
- `code.html` served at `/` by FastAPI's `StaticFiles` or a direct route.
- App runs on port `8000`.

## Non-Goals
- No user authentication or accounts.
- No persistent chat history across sessions (in-memory conversation per browser session only).
- No dark mode toggle (light mode is the primary experience per DESIGN.md).
- No third-party streaming availability lookups (e.g., "Is this on Netflix?") beyond what Gemini's training data covers.
- No production deployment configuration (Docker, CI/CD, HTTPS) — this is a learning/prototype build.

## Success Criteria
- A user can send a text message and receive a Markdown-rendered, domain-relevant response within 5 seconds on a standard connection.
- A user can upload a movie poster and receive a relevant response identifying or discussing it.
- Uploading an unrelated image (food photo, receipt) triggers a polite topic-guard message.
- Sending an empty message is impossible — the Send button remains disabled.
- A bad API key produces a visible, specific error in the chat rather than a silent failure or generic message.
- The UI matches `code.html` exactly — no redesign, no layout changes.
