
import pulp

def build_model(df, or_capacity=5, icu_capacity=10):
    model = pulp.LpProblem("OR_Scheduling", pulp.LpMinimize)

    x = pulp.LpVariable.dicts("schedule", df.index, cat="Binary")

    wait = pulp.lpSum([(i+1)*x[i] for i in df.index])
    model += wait

    model += pulp.lpSum([x[i] for i in df.index]) <= or_capacity
    model += pulp.lpSum([x[i] for i in df.index]) <= icu_capacity

    return model, x
