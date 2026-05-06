# Build Tasks — CineOtaku

## Task 1 — Set up project folder and dependencies
Create the project folder with `main.py`, `code.html`, `.env`, and `requirements.txt`. Add these packages to `requirements.txt`: `fastapi`, `uvicorn[standard]`, `google-generativeai`, `python-dotenv`, `python-multipart`.

## Task 2 — Load API key from .env
In `main.py`, use `python-dotenv` to load `.env` at startup and read `GEMINI_API_KEY`. Pass it to `google.generativeai.configure(api_key=...)`. If the key is missing, raise a clear startup error: `"GEMINI_API_KEY not set in .env"`.

## Task 3 — Serve code.html at GET /
Add a `GET /` route in FastAPI that returns `code.html` as a `FileResponse`. The file must be served from the same directory as `main.py`.

## Task 4 — Write the system instruction constant
Define `SYSTEM_INSTRUCTION` as a module-level string in `main.py`. It must instruct the model to be a helpful Movies & Anime specialist (CineOtaku), answer all domain questions freely with light disclaimers where appropriate, and refuse only: off-topic requests, harmful content, and requests requiring professional expertise outside entertainment.

## Task 5 — Build the /chat POST endpoint
Create a `POST /chat` endpoint that accepts `{ "message": str, "history": list }`, builds a Gemini chat session using `gemini-2.5-flash-lite` with the system instruction, sends the full conversation history plus the new message, and returns `{ "reply": str }`. Reject empty/whitespace messages with HTTP 400.

## Task 6 — Build the /vision POST endpoint
Create a `POST /vision` endpoint that accepts `multipart/form-data` with an `image` file field and an optional `prompt` text field. Read the image bytes, pass them as a Gemini multimodal input alongside a topic-guard instruction, and return `{ "reply": str }`. The model should confirm the image is movies/anime-related before answering; if not, return a polite redirect message.

## Task 7 — Add distinct error handling for 429 vs 403/GoogleAPIError
In both `/chat` and `/vision`: catch `ResourceExhausted` (HTTP 429) — sleep 2 seconds and retry once, then return a friendly "busy, try again" message if it still fails. Catch `PermissionDenied` and `GoogleAPIError` separately and return the actual exception message in the reply (e.g., `"API error: …"`) so students can debug bad keys. Catch all other exceptions, log with `traceback.format_exc()`, and return `"Something went wrong — please retry."`.

## Task 8 — Remove all demo/placeholder content from code.html
Delete the hardcoded user message bubble (`"Suggest some psychological thrillers"`), the bot response bubble (`"I recommend Perfect Blue…"`), and the movie card attachment div from `code.html`. The chat history area must be empty on page load.

## Task 9 — Inject marked.js and the renderMessage function
Add `<script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>` to the `<head>` of `code.html`. Write a `renderMessage(role, text)` JS function that creates the correct bubble DOM structure (user: right-aligned indigo bubble; bot: left-aligned white bubble with avatar). For bot messages set `bubble.innerHTML = marked.parse(text)` so `**bold**`, `*italic*`, and list syntax render as real HTML. For user messages use `textContent`.

## Task 10 — Add empty-send guard to the input
Wire a JS `input` event listener to the message text field. When `input.value.trim().length === 0`, set the Send button to `disabled`, add `opacity-50` and `cursor-not-allowed` classes, and remove pointer events. When the field has content, remove those classes and enable the button. This must fire on every keystroke.

## Task 11 — Wire the Send button and maintain conversation history
On Send click (and Enter key): trim the input, abort if empty, append a user bubble via `renderMessage`, push `{ role: "user", parts: [{ text }] }` to the local `history` array, clear the input, show a temporary "thinking…" bot bubble, call `POST /chat` with `{ message, history }`, replace the thinking bubble with the real reply rendered via `marked.parse`, and push the assistant turn to `history`.

## Task 12 — Wire the image upload button
Add a hidden `<input type="file" accept="image/*" id="imageInput">` to `code.html`. When the attach button (paperclip icon) is clicked, trigger `imageInput.click()`. On file selection, build a `FormData` with the file and optional prompt text, show a "Analyzing image…" thinking bubble, POST to `/vision`, and render the reply as a bot bubble.

## Task 13 — Wire the suggestion chips to auto-send
For each of the three suggestion chip buttons in the empty state, add an `onclick` handler that sets `input.value` to the chip's text and immediately triggers the send handler. The empty state container should hide once the first message is sent.

## Task 14 — Add CORS middleware and verify end-to-end
Add `CORSMiddleware` to the FastAPI app allowing all origins (for local dev). Start the server with `uvicorn main:app --reload --port 8000`, open `http://localhost:8000`, confirm: empty input blocks send, chips auto-send, text replies render Markdown correctly, image upload triggers topic verification, a deliberate bad API key shows the real error message in chat, and a 429 simulation shows the friendly retry message.
