import json
import math

# Load the base case JSON
with open("Python Assignment -2026/base_case.json", "r") as f:
    data = json.load(f)

# Reformat warehouses if needed
if isinstance(data["warehouses"], list):
    warehouses = {w["id"]: w["location"] for w in data["warehouses"]}
else:
    warehouses = data["warehouses"]

if isinstance(data["agents"], list):
    agents = [{"id": a["id"], "location": a["location"], "total_distance": 0.0, "packages_delivered": 0} for a in data["agents"]]
else:
    agents = [{"id": key, "location": value, "total_distance": 0.0, "packages_delivered": 0} for key, value in data["agents"].items()]

if isinstance(data["packages"], list):
    packages = []
    for p in data["packages"]:
        packages.append({
            "id": p["id"],
            "warehouse": p.get("warehouse_id") or p.get("warehouse"),
            "destination": p["destination"]
        })
else:
    packages = data["packages"]

# Run the simulation
for package in packages:
    w_loc = warehouses[package["warehouse"]]
    dest = package["destination"]
    
    nearest_agent = None
    min_dist = float("inf")
    
    for agent in agents:
        dist = math.sqrt((agent["location"][0] - w_loc[0])**2 + (agent["location"][1] - w_loc[1])**2)
        if dist < min_dist:
            min_dist = dist
            nearest_agent = agent
        elif dist == min_dist:
            if agent["total_distance"] < nearest_agent["total_distance"]:
                nearest_agent = agent
                
    # Update agent
    nearest_agent["total_distance"] += min_dist
    dist_to_dest = math.sqrt((w_loc[0] - dest[0])**2 + (w_loc[1] - dest[1])**2)
    nearest_agent["total_distance"] += dist_to_dest
    nearest_agent["location"] = dest
    nearest_agent["packages_delivered"] += 1

# Generate report
report = {}
best_agent_id = None
min_eff = float("inf")

for agent in agents:
    eff = agent["total_distance"] / agent["packages_delivered"] if agent["packages_delivered"] > 0 else 0.0
    report[agent["id"]] = {
        "packages_delivered": agent["packages_delivered"],
        "total_distance": round(agent["total_distance"], 2),
        "efficiency": round(eff, 2)
    }
    if eff < min_eff and agent["packages_delivered"] > 0:
        min_eff = eff
        best_agent_id = agent["id"]

report["best_agent"] = best_agent_id
print(json.dumps(report, indent=2))
