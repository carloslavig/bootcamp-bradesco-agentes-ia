# Detecção de anomalias em transações de cartão

Notebook: `deteccao_anomalias.ipynb` (gerado de `notebook.py`). Base pública carregada pelo link, sem baixar.
Fluxo: explorar (0,17% de fraude), preparar (log1p, StandardScaler em Pipeline, split estratificado), treinar (regressão logística, Random Forest com class_weight, XGBoost), avaliar (recall, ROC, curva precisão-recall), ajustar (limiar 0,3 e GridSearchCV por recall) e explicar (importância e SHAP).

## Rodar
No Google Colab: Arquivo > Fazer upload do notebook e `Executar tudo` (o Colab já tem as bibliotecas; para o SHAP use `!pip install shap` se faltar).
Local: `pip install pandas scikit-learn xgboost shap matplotlib`.

Testado com dados sintéticos do mesmo formato (`TESTE_SINTETICO=1`). Os números reais virão ao rodar na base oficial. Escreva sua conclusão com os resultados reais.
