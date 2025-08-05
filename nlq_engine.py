import numpy as np
from datetime import datetime

class SCAnalytics:
    """Supply chain analytics engine with KPI monitoring and anomaly detection."""
    def __init__(self):
        self.records = []
        self.alerts = []
        self.thresholds = {"fill_rate": 95, "otd": 93, "inventory_turns": 6, "cost_per_order": 25}

    def add_record(self, record):
        self.records.append({**record, "timestamp": datetime.now().isoformat()})
        self._check_thresholds(record)

    def _check_thresholds(self, record):
        for metric, threshold in self.thresholds.items():
            val = record.get(metric)
            if val is None: continue
            if metric in ("fill_rate", "otd", "inventory_turns"):
                if val < threshold:
                    severity = "critical" if val < threshold * 0.9 else "warning"
                    self.alerts.append({"metric": metric, "value": round(val, 2), "threshold": threshold, "severity": severity})
            else:
                if val > threshold:
                    severity = "critical" if val > threshold * 1.3 else "warning"
                    self.alerts.append({"metric": metric, "value": round(val, 2), "threshold": threshold, "severity": severity})

    def summary(self):
        if not self.records: return {"count": 0}
        vals = {}
        for r in self.records:
            for k, v in r.items():
                if isinstance(v, (int, float)):
                    vals.setdefault(k, []).append(v)
        stats = {k: {"mean": round(np.mean(v), 2), "min": round(min(v), 2), "max": round(max(v), 2), "std": round(np.std(v), 2)} for k, v in vals.items()}
        return {
            "count": len(self.records), "alerts": len(self.alerts),
            "critical": sum(1 for a in self.alerts if a["severity"] == "critical"),
            "stats": stats
        }

if __name__ == "__main__":
    engine = SCAnalytics()
    rng = np.random.default_rng(42)
    for _ in range(30):
        engine.add_record({
            "fill_rate": rng.normal(94, 3), "otd": rng.normal(92, 4),
            "inventory_turns": rng.normal(5.5, 1), "cost_per_order": rng.normal(22, 5)
        })
    s = engine.summary()
    print(f"Records: {s['count']}, Alerts: {s['alerts']} (Critical: {s['critical']})")
    for a in engine.alerts[:5]: print(f"  {a['severity'].upper()}: {a['metric']}={a['value']} (threshold={a['threshold']})")
