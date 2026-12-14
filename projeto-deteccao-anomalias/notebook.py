# %% [markdown]
# # Detecção de Anomalias em Transações de Cartão (fraude)
# Só 0,17% das transações são fraude, então **acurácia engana**: o foco é recall, precisão e F1 da classe de fraude.
# Passos: explorar, preparar, treinar, avaliar, ajustar e explicar.

# %%
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, roc_auc_score, average_precision_score,
                             recall_score, RocCurveDisplay, PrecisionRecallDisplay)
from xgboost import XGBClassifier

URL = "https://storage.googleapis.com/download.tensorflow.org/data/creditcard.csv"
SEED = 42

# %% [markdown]
# ## 1. Explorar

# %%
def carregar():
    # TESTE_SINTETICO=1 gera dados falsos com o mesmo formato, só para testar o código sem baixar a base.
    if os.environ.get("TESTE_SINTETICO"):
        rng = np.random.default_rng(SEED)
        n = 20000
        df = pd.DataFrame(rng.normal(size=(n, 28)), columns=[f"V{i}" for i in range(1, 29)])
        df["Time"] = np.arange(n)
        df["Amount"] = rng.exponential(80, n)
        df["Class"] = (rng.random(n) < 0.02).astype(int)
        df.loc[df.Class == 1, ["V1", "V3", "V14"]] += [-3, -3, -4]
        return df
    return pd.read_csv(URL)

df = carregar()
print(df.shape)
df.head()

# %%
print(df["Class"].value_counts(normalize=True))
print("Nulos:", int(df.isna().sum().sum()))

# %% [markdown]
# ## 2. Preparar
# Log do valor com `np.log1p`, padronização com `StandardScaler` (dentro do Pipeline, para não vazar dados do teste) e split com `stratify`.

# %%
df["Amount_log"] = np.log1p(df["Amount"])
X = df.drop(columns=["Class", "Amount"])
y = df["Class"]
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=SEED)
print("Fraude no treino:", round(y_treino.mean(), 4), "| no teste:", round(y_teste.mean(), 4))

# %% [markdown]
# ## 3. Treinar: regressão logística (baseline), Random Forest e XGBoost

# %%
peso = (y_treino == 0).sum() / (y_treino == 1).sum()
modelos = {
    "Regressão logística": Pipeline([("esc", StandardScaler()),
        ("m", LogisticRegression(max_iter=1000, class_weight="balanced"))]),
    "Random Forest": Pipeline([("esc", StandardScaler()),
        ("m", RandomForestClassifier(n_estimators=100, class_weight="balanced", n_jobs=-1, random_state=SEED))]),
    "XGBoost": Pipeline([("esc", StandardScaler()),
        ("m", XGBClassifier(n_estimators=200, max_depth=4, scale_pos_weight=peso,
                            eval_metric="aucpr", n_jobs=-1, random_state=SEED))]),
}
for nome, modelo in modelos.items():
    modelo.fit(X_treino, y_treino)

# %% [markdown]
# ## 4. Avaliar (olhando a classe de fraude)

# %%
linhas = []
for nome, modelo in modelos.items():
    prob = modelo.predict_proba(X_teste)[:, 1]
    pred = (prob >= 0.5).astype(int)
    linhas.append({"modelo": nome,
                   "recall_fraude": recall_score(y_teste, pred),
                   "AUC_ROC": roc_auc_score(y_teste, prob),
                   "AUC_PR": average_precision_score(y_teste, prob)})
tabela = pd.DataFrame(linhas).set_index("modelo").round(3)
tabela

# %%
melhor = tabela["recall_fraude"].idxmax()
print("Melhor recall:", melhor)
print(classification_report(y_teste, modelos[melhor].predict(X_teste), digits=3))

fig, eixos = plt.subplots(1, 2, figsize=(11, 4))
for nome, modelo in modelos.items():
    RocCurveDisplay.from_estimator(modelo, X_teste, y_teste, ax=eixos[0], name=nome)
    PrecisionRecallDisplay.from_estimator(modelo, X_teste, y_teste, ax=eixos[1], name=nome)
eixos[0].set_title("Curva ROC")
eixos[1].set_title("Curva de precisão e recall (a mais útil aqui)")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## 5. Ajustar: limiar de decisão e GridSearchCV pelo recall
# Baixar o limiar de 0,5 para 0,3 pega mais fraudes, ao custo de mais alarmes falsos.

# %%
modelo_final = modelos[melhor]
prob = modelo_final.predict_proba(X_teste)[:, 1]
for limiar in (0.5, 0.3):
    pred = (prob >= limiar).astype(int)
    rel = classification_report(y_teste, pred, output_dict=True, zero_division=0)["1"]
    print(f"limiar {limiar}: recall {rel['recall']:.3f} | precisão {rel['precision']:.3f} | F1 {rel['f1-score']:.3f}")

# %%
pipe = Pipeline([("esc", StandardScaler()),
                 ("m", RandomForestClassifier(class_weight="balanced", n_jobs=-1, random_state=SEED))])
grade = {"m__n_estimators": [100, 200], "m__max_depth": [None, 12]}
busca = GridSearchCV(pipe, grade, scoring="recall", cv=3, n_jobs=-1)
busca.fit(X_treino, y_treino)
print("Melhores parâmetros:", busca.best_params_)
prob_busca = busca.best_estimator_.predict_proba(X_teste)[:, 1]
print("Recall no teste (limiar 0,3):", round(recall_score(y_teste, (prob_busca >= 0.3).astype(int)), 3))

# %% [markdown]
# ## 6. Explicar: importância das variáveis e SHAP

# %%
rf_pipe = modelos["Random Forest"]
importancia = pd.Series(rf_pipe.named_steps["m"].feature_importances_, index=X.columns).sort_values(ascending=False)
importancia.head(10).plot.barh(title="Top 10 variáveis (Random Forest)").invert_yaxis()
plt.show()

# %%
import shap
xgb = modelos["XGBoost"]
amostra = X_teste.sample(min(500, len(X_teste)), random_state=SEED)
valores = shap.TreeExplainer(xgb.named_steps["m"]).shap_values(xgb.named_steps["esc"].transform(amostra))
shap.summary_plot(valores, xgb.named_steps["esc"].transform(amostra), feature_names=list(X.columns))

# %% [markdown]
# ## Conclusão
# - Acurácia não serve aqui; escolhi os modelos por recall e AUC-PR da fraude.
# - Baixar o limiar para 0,3 trocou precisão por recall: decisão de negócio, pois fraude perdida custa mais que um alarme falso.
# - SHAP e importâncias mostram quais componentes (V1 a V28, valor) mais pesam em cada alerta.
# - Próximos passos: under/oversampling, Random Forest no Pipeline com limiar ajustado, mais hiperparâmetros.
