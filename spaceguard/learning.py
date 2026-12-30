"""Extension IA: fenêtres synthétiques indépendantes, pas de données de vol."""
import random
from .evaluation import metrics

FEATURES = ("mean_latency_ms", "jitter_ms", "mean_interval_s", "loss_ratio")

def samples(seed, normal_count, anomaly_count):
    rng = random.Random(seed)
    result = []
    for i in range(normal_count + anomaly_count):
        anomalous = i >= normal_count
        x = [max(0.1, rng.gauss(8, 1.5)), max(0.05, rng.gauss(1.2, 0.4)),
             max(0.1, rng.gauss(1.0, .06)), max(0, min(1, rng.gauss(.02, .015)))]
        if anomalous:
            # Dégradations variées; les labels ne font pas partie des features.
            kind = rng.choice([0, 1, 2, 3])
            increments = [rng.uniform(3, 25), rng.uniform(1, 10), rng.uniform(.12, 1.6), rng.uniform(.06, .5)]
            x[kind] += increments[kind]
            x[3] = min(1, x[3])
        result.append((x, anomalous))
    rng.shuffle(result)
    return result

def fit_model():
    from sklearn.ensemble import IsolationForest
    train = samples(10, 400, 0)
    model = IsolationForest(n_estimators=100, contamination=.03, random_state=42, n_jobs=1)
    model.fit([x for x, _ in train])
    return model

def analyse():
    model = fit_model()
    test = samples(99, 180, 60)
    pred = model.predict([x for x, _ in test])
    rows = [{"actual": label, "predicted": int(p) == -1} for (_, label), p in zip(test, pred)]
    rules = [{"actual": label, "predicted": x[0]>14 or x[1]>3 or x[2]>1.25 or x[3]>.12}
             for x, label in test]
    return {"features": list(FEATURES), "train_normal": 400, "test_normal": 180,
            "test_anomalous": 60, "isolation_forest": metrics(rows), "threshold_baseline": metrics(rules),
            "note": "Test indépendant synthétique; ne valide ni HMAC ni performance réelle en orbite."}
