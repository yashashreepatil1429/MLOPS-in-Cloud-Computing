# Day 01: MLOps Introduction

## What is AI?

Artificial Intelligence (AI) is the field of creating systems that perform tasks requiring human-like intelligence, such as reasoning, learning, understanding language, perception, and decision-making.

## What is ML?

Machine Learning (ML) is a subset of AI that enables systems to learn patterns from data and improve their performance without being explicitly programmed for every task.

## Advantages of ML

- Identifies patterns in large and complex datasets.
- Automates repetitive and data-driven decisions.
- Improves as more relevant data becomes available.
- Supports personalized recommendations and experiences.
- Can adapt to changing patterns better than fixed rules.
- Reduces manual rule-writing for complex problems.

## Applications of ML

- **Healthcare:** Disease prediction, medical image analysis, and patient risk assessment.
- **Finance:** Fraud detection, credit scoring, and algorithmic trading.
- **Retail:** Recommendation systems, demand forecasting, and price optimization.
- **Transportation:** Route planning and autonomous vehicles.
- **Natural Language Processing:** Chatbots, translation, sentiment analysis, and text summarization.
- **Computer Vision:** Face recognition, object detection, and quality inspection.
- **Cybersecurity:** Malware detection and anomaly detection.
- **Manufacturing:** Predictive maintenance and defect detection.

## MLOps

MLOps means **Machine Learning + Operations**. It combines ML, software engineering, and DevOps practices to build, deploy, monitor, and maintain machine learning systems reliably and efficiently in production.

## ML Workflow: Data -> Learn -> Predict

1. **Data:** Collect, clean, validate, and prepare relevant input data.
2. **Learn:** Train an ML model by allowing it to find patterns in historical data.
3. **Predict:** Use the trained model to generate predictions or decisions for new data.

The complete workflow also includes testing, deployment, monitoring, retraining, and governance.

## What is DL?

Deep Learning (DL) is a subset of Machine Learning that uses artificial neural networks with many layers. It is especially effective for large datasets and complex tasks such as image recognition, speech recognition, and language generation.

## Traditional Programming vs. Machine Learning

| Traditional Programming | Machine Learning |
|---|---|
| Developers provide rules and input data. | Developers provide input data and expected outputs. |
| The system uses fixed rules to produce output. | The system learns patterns and builds a model. |
| Rules must be changed manually when requirements change. | The model can be retrained with updated data. |
| Works well when rules are clear and deterministic. | Works well for complex patterns that are difficult to define with rules. |

**Traditional example:** `Rules + Input -> Output`

**Machine learning example:** `Input + Output -> Model -> Prediction`

## Python Basics

### Functions

A function is a reusable block of code that performs a specific task. It can accept parameters and return a result.

```python
def add_two_numbers(a, b):
    return a + b

result = add_two_numbers(10, 20)
print(result)
```

Output:

```text
30
```

### Lists

A list is an ordered, mutable collection of values. It can store items of the same or different types.

```python
a = [10, 20, 30, 40, 50]
print(a)
```

Output:

```text
[10,20,30,40,50]
```

### Dictionaries

A dictionary stores data as key-value pairs. It is useful for representing structured information.

```python
student = {
    "name": "Ram",
    "age": 21,
}
print(student["name"])
```

Output:

```text
Ram
```

