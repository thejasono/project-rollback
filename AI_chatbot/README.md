# AI Chatbot Service

This service exposes an educational question‑answering endpoint powered by a pre‑trained Mistral model. The model weights must be available locally before the service starts because the loader is configured with `local_files_only=True`.

## Downloading the model

1. **Install the Hugging Face CLI** (requires Python >=3.10):
   ```bash
   pip install "huggingface_hub[cli]"
   ```
2. **Authenticate with Hugging Face (once per machine):**
   ```bash
   huggingface-cli login
   ```
3. **Fetch the model weights:**
   ```bash
   huggingface-cli download mistralai/Mistral-7B-Instruct-v0.2 \
     --local-dir ~/models/mistral-7b-instruct \
     --local-dir-use-symlinks False
   ```
   Adjust the `--local-dir` path as desired. Ensure there is at least **13 GB** of free disk space.

## Using a custom location

Set the `MISTRAL_MODEL` environment variable to point to either the downloaded directory or a different compatible model name:
```bash
export MISTRAL_MODEL="~/models/mistral-7b-instruct"
```
If `MISTRAL_MODEL` is unset the service defaults to `mistralai/Mistral-7B-Instruct-v0.2` and looks for the weights in the Hugging Face cache.

## Running the service

Once the model is present locally:
```bash
cd AI_chatbot
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python server.py
```
The server exposes a `/health` endpoint and a `/chat` endpoint for asking questions. The `/chat` endpoint expects a JSON payload with a `message` field and returns a JSON reply. For example:

```bash
curl -X POST http://localhost:8000/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "What is 2+2?"}'
```

If the model cannot be found, responses will be empty strings.
