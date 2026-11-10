# -*- coding: utf-8 -*-
"""Objectif 10K - Financial SaaS & Monetization Simulator"""
def simulate_saas_metrics(initial_users, monthly_growth_rate=0.15, price_per_user=19.99, churn_rate=0.03, months=12):
    results = []
    users = initial_users
    for m in range(1, months + 1):
        churned = int(users * churn_rate)
        new_users = int(users * monthly_growth_rate)
        users = users - churned + new_users
        mrr = users * price_per_user
        results.append({"month": m, "active_users": users, "mrr": round(mrr, 2), "arr": round(mrr * 12, 2)})
    return {
        "target_reached": results[-1]["mrr"] >= 10000.0,
        "final_mrr": results[-1]["mrr"],
        "final_users": results[-1]["active_users"],
        "projection": results
    }
