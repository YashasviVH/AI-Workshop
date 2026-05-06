# Implementation Plan — CineOtaku

## Stack
| Layer | Choice |
|---|---|
| Backend | FastAPI (Python 3.11+) |
| AI SDK | `google-generativeai` Python SDK |
| Model | `gemini-2.5-flash-lite` |
| Frontend | Vanilla JS — `code.html` used as-is, no redesign |
| Markdown rendering | `marked.js` via CDN injected into `code.html` |
| Config | `python-dotenv` — `GEMINI_API_KEY` from `.env` |
| Server | Uvicorn on port `8000` |

## Free Tier Limits (gemini-2.5-flash-lite)
- 15 RPM · 1,000 RPD · 1M token context window · Multimodal supported

---

## Project Structure
```
cineotaku/
├── main.py          # FastAPI app — all routes
├── .env             # GEMINI_API_KEY=your_key_here
├── requirements.txt
└── code.html        # UI — served at /
```

---

## Components — Build Order

### 1. Environment & Dependencies
Install: `fastapi`, `uvicorn`, `google-generativeai`, `python-dotenv`, `python-multipart`.  
Create `.env` with `GEMINI_API_KEY=`.  
Create `requirements.txt`.

### 2. FastAPI App Shell (`main.py`)
Initialize FastAPI app.  
Load `GEMINI_API_KEY` via `python-dotenv` at startup.  
Configure `google.generativeai` with the key.  
Mount `code.html` at `GET /` using a direct file response (avoids needing a `static/` folder).

### 3. System Instruction
Define the system prompt as a module-level constant:
- Bot is CineOtaku, a Movies & Anime specialist.
- Answer all domain questions helpfully: recommendations, watch orders, lore, character analysis, release info, studios, directors, filler guidance.
- Add light disclaimers only where genuinely useful (e.g., "streaming availability may vary by region").
- Refuse: off-topic requests (politely redirect), harmful content, requests requiring professional advice outside entertainment.
- Never refuse routine entertainment questions out of excessive caution.

### 4. `/chat` POST Endpoint
**Request body:** `{ "message": str, "history": list[dict] }`  
**Logic:**
1. Validate message is non-empty (400 if whitespace-only).
2. Build conversation history as Gemini `Content` objects.
3. Call `model.generate_content()` with system instruction + history + new message.
4. Return `{ "reply": str }`.

**Error handling:**
- Catch `google.api_core.exceptions.ResourceExhausted` (429): sleep 2s, retry once. If still failing, return `{ "reply": "I'm a bit busy right now — try again in a moment!" }`.
- Catch `google.api_core.exceptions.PermissionDenied` and `google.generativeai.types.GoogleAPIError`: return `{ "reply": f"API error: {str(e)}" }` — do NOT use the generic busy message.
- Catch all other exceptions: log with `traceback`, return `{ "reply": "Something went wrong — please retry." }`.

### 5. `/vision` POST Endpoint
**Request:** `multipart/form-data` — `image` (file) + optional `prompt` (str).  
**Logic:**
1. Read image bytes, detect MIME type.
2. Build Gemini multimodal prompt: first ask the model to verify if the image is movies/anime-related, then answer if yes.
3. System instruction wraps this to enforce topic guard.
4. Return `{ "reply": str }`.

**Same error handling** as `/chat`.

### 6. Frontend Wiring in `code.html`
Inject the following into `code.html` (do not alter layout or styles):

**a) marked.js via CDN** — add to `<head>`:
```html
<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
```

**b) Remove all demo/placeholder content** — delete the hardcoded user message bubble, bot response bubble, and movie card from the HTML. The chat history area starts empty.

**c) Conversation state** — maintain a `history` array in JS, updated after each exchange.

**d) `renderMessage(role, text)` function** — creates a bubble DOM node. For bot messages, set `innerHTML = marked.parse(text)` so `**bold**` and `*italic*` render correctly. For user messages, use `textContent` (no Markdown needed).

**e) Send handler** — reads input value, trims whitespace, blocks if empty. Appends user bubble, clears input, disables Send, calls `POST /chat`, appends bot bubble with rendered Markdown, re-evaluates Send state.

**f) Image upload handler** — wires the attach button to a hidden `<input type="file" accept="image/*">`. On file select, sends `FormData` to `POST /vision`, appends bot response.

**g) Empty-send guard** — `input.addEventListener('input', ...)` toggles Send button's `disabled` state and `opacity-50 cursor-not-allowed` classes based on `input.value.trim().length > 0`.

**h) Suggestion chip wiring** — each chip's `onclick` sets `input.value = chip text` then triggers the send handler.

**i) Loading indicator** — append a temporary "thinking…" bubble while awaiting the API response; replace it with the real reply on resolution.

### 7. CORS
Add `CORSMiddleware` allowing `*` origins for local development (students often open `code.html` directly).

### 8. Run
```
uvicorn main:app --reload --port 8000
```

---

## Key Constraints
- **Never redesign the UI.** All JS additions are injected into `code.html`; the visual output must match `screen.png` exactly.
- **Markdown is mandatory.** Gemini returns `**text**` and `*text*` — without `marked.js` these appear as raw symbols in the chat.
- **Empty send is blocked at the frontend.** The backend also validates (400) as a second layer.
- **Error distinction is non-negotiable.** 429 → friendly retry message. 403/PermissionDenied → show actual API error string.
