"""Reorder points with demand variability."""
import math
import statistics

def solve(data):
    demand, lead, z, stock = data
    if not demand or lead < 0 or z < 0:
        raise ValueError("Invalid inputs")
    mean = statistics.mean(demand)
    sigma = statistics.pstdev(demand)
    point = mean*lead + z*sigma*math.sqrt(lead)
    return {"reorder_point": round(point,2), "reorder": stock <= point}

if __name__ == "__main__":
    import json, sys
    from pathlib import Path
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("demo.json")
    print(json.dumps(solve(json.loads(path.read_text(encoding="utf-8"))), indent=2))
