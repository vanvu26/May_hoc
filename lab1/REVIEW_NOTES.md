# Review and Logic Fixes

## Final project review

The project was updated to use the larger `Data/emails.csv` dataset instead of the preliminary `spam.csv` dataset. The new dataset contains 5,728 raw records with two columns: `text` and `spam`.

## Dataset findings

- Raw records: 5,728
- Raw labels: 4,360 ham (`0`) and 1,368 spam (`1`)
- Missing values: none
- Duplicate raw text records: 33
- Duplicate cleaned text records removed by the project: 223
- Final usable unique records: 5,505
- Final usable class distribution: 4,138 ham and 1,367 spam

The larger dataset is much more appropriate for the Practice 1 task than the original development dataset, which contained only a handful of unique messages repeated many times.

## Current implementation

- Read `Data/emails.csv` using paths relative to the project root.
- Validate the `text` and `spam` columns.
- Convert `0/1` targets to `ham/spam` labels.
- Clean HTML tags, URLs, punctuation, repeated spaces, and letter case.
- Remove duplicate cleaned email texts before splitting.
- Use a stratified 80/20 train/test split with `random_state=42`.
- Use TF-IDF with English stop-word removal.
- Use Multinomial Naive Bayes for binary classification.
- Use GridSearchCV to compare unigram vs unigram+bigram features and several `alpha` values.
- Use 3-fold cross-validation and macro-F1 scoring for efficient and balanced hyperparameter selection.
- Force consistent class order: `ham`, `spam` in reports and the confusion matrix.
- Save the complete trained pipeline as `models/spam_pipeline.pkl`.
- Provide `predict_email()` for unseen messages.

## Final test result

Using the updated dataset and current code, the best parameters were:

- `tfidf__ngram_range = (1, 2)`
- `clf__alpha = 0.1`
- Best cross-validation macro-F1: 0.9762

Test results:

- Accuracy: 98.82%
- Ham Precision: 99.16%
- Ham Recall: 99.28%
- Ham F1-score: 99.22%
- Spam Precision: 97.79%
- Spam Recall: 97.44%
- Spam F1-score: 97.61%
- Macro F1-score: 98.42%

Confusion matrix (`ham`, `spam` order): `[[822, 6], [7, 266]]`.

The demonstration email was classified as spam with approximately 89.36% predicted probability for the spam class.

## Important interpretation

The high score is a result on this dataset and test split. It should not be described as proof that the model will achieve the same performance on every real-world email environment.
