#!/usr/bin/env python3
"""
Unauthorized-use tracker.
Records a potential breach and emits a DRAFT notice + DRAFT invoice config.
Transmission and live Stripe actions require explicit authorization from Cory Miller.
"""

import json
import sys
from datetime import datetime, timezone

def create_draft_record(entity: str, artifact_id: str, observed_use: str, proposed_amount: float = None):
    now = datetime.now(timezone.utc)
    return {
        "record_id": f"UU-{now.strftime('%Y%m%d%H%M%S')}",
        "timestamp": now.isoformat(),
        "entity": entity,
        "artifact_id": artifact_id,
        "observed_use": observed_use,
        "status": "DRAFT – Awaiting Cory Miller approval",
        "notice": {
            "status": "DRAFT",
            "ai_can_transmit": False,
            "response_window_days": 7
        },
        "invoice_config": {
            "status": "DRAFT",
            "amount": proposed_amount,
            "currency": "USD",
            "due_days": 7,
            "stripe_object_created": False,
            "ai_can_create_or_send": False,
            "beneficiary": "Cory Miller / QuickPrompt Solutions"
        },
        "next_action": "Human authorization required before transmission or invoice creation"
    }

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python unauthorized_use_tracker.py <entity> <artifact_id> <observed_use> [proposed_amount]")
        sys.exit(1)
    entity = sys.argv[1]
    artifact_id = sys.argv[2]
    observed_use = sys.argv[3]
    amount = float(sys.argv[4]) if len(sys.argv) > 4 else None
    record = create_draft_record(entity, artifact_id, observed_use, amount)
    print(json.dumps(record, indent=2))
