"""
Modal Webhook Handler
Handles incoming webhook requests and routes them to appropriate directives.
"""

import modal
import json
import os
from pathlib import Path

# Create Modal app
app = modal.App("agentic-webhooks")

# Load webhook configuration
webhooks_config_path = Path(__file__).parent / "webhooks.json"
with open(webhooks_config_path) as f:
    WEBHOOKS = json.load(f)["webhooks"]

@app.function()
@modal.web_endpoint(method="POST")
def webhook_handler(request_data: dict):
    """
    Main webhook handler that routes requests to appropriate directives.
    """
    # Extract webhook slug from request
    slug = request_data.get("slug")

    if not slug:
        return {
            "error": "Missing webhook slug",
            "status": 400
        }

    # Find matching webhook config
    webhook_config = next((w for w in WEBHOOKS if w["slug"] == slug), None)

    if not webhook_config:
        return {
            "error": f"Unknown webhook slug: {slug}",
            "status": 404
        }

    # TODO: Implement directive execution logic
    # 1. Load directive file
    # 2. Parse directive instructions
    # 3. Execute with allowed tools
    # 4. Return results

    return {
        "message": "Webhook received",
        "slug": slug,
        "directive": webhook_config.get("directive_path"),
        "status": 200
    }


if __name__ == "__main__":
    # Deploy: modal deploy execution/modal_webhook.py
    print("Modal webhook app defined. Deploy with: modal deploy execution/modal_webhook.py")
