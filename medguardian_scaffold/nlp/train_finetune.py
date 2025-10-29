"""
Fine-tuning script using Hugging Face Transformers Trainer
- Trains a small classifier to detect "self-report" vs "other" based on text.
- This is a runnable template using local CSV with columns: text,label
- Install: pip install transformers datasets accelerate
"""
import os
from datasets import load_dataset, DatasetDict, Dataset
from transformers import AutoTokenizer, AutoModelForSequenceClassification, TrainingArguments, Trainer
import numpy as np
import pandas as pd

MODEL_NAME = os.getenv("HF_BASE_MODEL", "distilbert-base-uncased")
OUT_DIR = "nlp/hf_outputs"

def prepare_dataset(csv_path="nlp/self_report_sample.csv"):
    df = pd.read_csv(csv_path)
    ds = Dataset.from_pandas(df)
    # split
    dtrain = ds.train_test_split(test_size=0.2, seed=42)
    return dtrain

def tokenize(batch, tokenizer):
    return tokenizer(batch["text"], truncation=True, padding="max_length", max_length=128)

def main():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    ds = prepare_dataset()
    ds = ds.map(lambda x: tokenize(x, tokenizer), batched=True)
    label_list = sorted(list(set(ds["train"]["label"])))
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_NAME, num_labels=len(label_list))
    args = TrainingArguments(output_dir=OUT_DIR, evaluation_strategy="epoch", per_device_train_batch_size=8, per_device_eval_batch_size=16, num_train_epochs=1, save_total_limit=2)
    trainer = Trainer(model=model, args=args, train_dataset=ds["train"], eval_dataset=ds["test"], tokenizer=tokenizer)
    trainer.train()

if __name__ == "__main__":
    main()
