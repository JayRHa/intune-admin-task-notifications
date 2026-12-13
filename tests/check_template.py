"""Validate the public placeholders without an Azure login."""
import json
from pathlib import Path

template = json.loads(Path("azuredeploy.json").read_text())
params = json.loads(Path("azuredeploy.parameters.json").read_text())["parameters"]
for key, value in params.items():
    expected = template["parameters"][key]["type"].lower()
    assert isinstance(value["value"], {"string": str, "int": int}[expected]), key
for key, definition in template["parameters"].items():
    assert key in params or "defaultValue" in definition, key
for key in ("teamsGroupId", "teamsChannelId"):
    assert params[key]["value"].startswith("YOUR-"), key
print("Validated template parameters and example identifiers")
