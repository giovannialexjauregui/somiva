# Example research question

SOMIVA's science is N-of-1: one person studied carefully over time. The plan is written down before looking at results, and a null result counts as a result.

## Question

Is a late evening meal associated with shorter sleep and lower next-morning energy for this person? And does combining sleep, meal timing, activity and EEG features predict next-morning energy better than simple baselines, on days the model never saw?

## Data

| Signal | Source | Known limit |
|---|---|---|
| Meal timing and rough size | 30-second meal notes | Self-reported, no calorie counting |
| Sleep duration | Wearable estimate + morning note | An estimate, not a sleep lab |
| Steps and heart rate | Wearable | Estimates; depend on signal quality |
| Next-morning energy | 0–10 self-rating | Self-report |
| EEG band power (optional) | 8-channel research headset, 10-minute routine | Exploratory only, no diagnosis |
| Caffeine timing | Quick note | Possible confounder |

## Method

1. **Pre-register** outcomes, time lags and the comparison models.
2. **Quality control:** units, clock drift, artifacts, missing days kept visible.
3. **Personal baseline:** rolling 14-day median and robust spread.
4. **Association:** compare next-morning energy after late vs earlier meals, adjusting for sleep and caffeine as confounders.
5. **Prediction test:** train on early days, test on later held-out days. Compare:
   - persistence (tomorrow = last rating)
   - personal average
   - one signal (sleep only)
   - multimodal (sleep + late meal + steps + EEG)
6. **Uncertainty:** report intervals, not single numbers.
7. **Report** every result, including "no meaningful gain".

## Hypotheses

- **H1:** the multimodal model forecasts next-morning energy better than the best simple baseline on held-out days.
- **H0:** no meaningful gain. This is also a valid, publishable result.

## Limits

This describes one person's associations, not causes, and does not generalize to other people. Nothing here is medical advice. Any study on a person follows a plan agreed with a qualified clinician and an ethics review.

Try the method on synthetic data with `tools/generate_synthetic.py`.
