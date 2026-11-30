import json
import os
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)

with open(os.path.join(ROOT_DIR, "config.json"), "r", encoding="utf-8") as f:
    cfg = json.load(f)

pod_dir = os.path.join(ROOT_DIR, "03_print_on_demand", "assets_ready")
designs = [n for n in os.listdir(pod_dir) if n.lower().endswith((".png", ".jpg", ".jpeg", ".svg"))]

manifest = {
    "creator_handle": cfg.get("creator_handle", "#dwbspringfield"),
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "digital_products_dir": os.path.join(ROOT_DIR, "02_digital_products"),
    "pod_ready_count": len(designs),
    "pod_files": designs,
    "obs_target": cfg["free_apis_and_tools"]["obs_websocket_default"]
}

out_path = os.path.join(ROOT_DIR, "03_print_on_demand", "manifest.json")
with open(out_path, "w", encoding="utf-8") as out:
    json.dump(manifest, out, indent=2)

print(f"Updated manifest for {manifest['creator_handle']} ({len(designs)} POD files indexed).")
