# Detecção de anomalias em transações de cartão

Notebook: `deteccao_anomalias.ipynb` (gerado de `notebook.py`). Base pública carregada pelo link, sem baixar.
Fluxo: explorar (0,17% de fraude), preparar (log1p, StandardScaler em Pipeline, split estratificado), treinar (regressão logística, Random Forest com class_weight, XGBoost), avaliar (recall, ROC, curva precisão-recall), ajustar (limiar 0,3 e GridSearchCV por recall) e explicar (importância e SHAP).

## Rodar
No Google Colab: Arquivo > Fazer upload do notebook e `Executar tudo` (o Colab já tem as bibliotecas; para o SHAP use `!pip install shap` se faltar).
Local: `pip install pandas scikit-learn xgboost shap matplotlib`.

Testado com dados sintéticos do mesmo formato (`TESTE_SINTETICO=1`). Os números reais virão ao rodar na base oficial. Escreva sua conclusão com os resultados reais.

## Resultados na base real (284.807 transações, 0,17% de fraude)
Rodei o notebook inteiro na base oficial (split 75/25 estratificado, 123 fraudes no teste).

| Situação | Recall da fraude | Precisão da fraude |
|---|---|---|
| Melhor recall no limiar 0,5 (regressão logística, `class_weight='balanced'`) | 0,886 | 0,062 |
| Mesmo modelo, limiar 0,3 | 0,911 | 0,028 |
| Random Forest do GridSearchCV (200 árvores, `max_depth=12`), limiar 0,3 | 0,846 | n/d |

Leitura: a acurácia de 0,977 do melhor modelo esconde o problema real. Ele acha 89% das fraudes, mas só 6% dos alertas são fraude de verdade. Baixar o limiar para 0,3 sobe o recall (0,886 para 0,911) e derruba a precisão (0,062 para 0,028): mais fraudes pegas, muito mais alarmes falsos. A escolha do limiar é decisão de negócio (custo de uma fraude perdida contra o de um cliente barrado à toa).
Limites: um único split, sem validação cruzada do modelo final, e o Random Forest ficou com recall menor que o baseline linear neste split. Próximos passos: undersampling/oversampling e ajuste de limiar no Pipeline do Random Forest.
