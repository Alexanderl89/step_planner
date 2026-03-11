# step_planner
Dataset creation and fine-tuning for an agent whose purpose is to take a question, break it down into multiple sub-questions, and categorize each as a fact-based, calculation-based, or logic-based sub-question.

## Dataset
The dataset consists of complex questions that are decomposed into structured sub-questions. Each sub-question is categorized by reasoning type (fact-based, calculation-based, or logic-based) to help the model learn systematic problem decomposition and classification patterns.

## Fine-tuning
The model is fine-tuned using this structured dataset to learn how to break down complex queries into manageable sub-questions while accurately categorizing the reasoning approach required for each step. This enables more transparent and methodical problem-solving.

## Dataset Repository
The training dataset is available on HuggingFace: [Alindstroem89/reasoning_structured_output](https://huggingface.co/datasets/Alindstroem89/reasoning_structured_output)
