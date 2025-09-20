#!/usr/bin/env bash
# SPDX-License-Identifier: MIT
# Copyright (c) 2025 Chua Hou

set -euo pipefail

curl -X POST https://api.telegram.org/bot${TG_API_KEY}/setWebhook -H "Content-Type: application/json" -d "{\"url\": \"${WEBHOOK_URL}\", \"allowed_updates\": [\"message\"], \"drop_pending_updates\": true}"
