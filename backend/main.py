from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from math import log
import pandas as pd

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    text: str


# Preparing data
df = pd.read_csv('data.csv')
nspm = []
spm = []
for i in range(len(df)):
    if df['label'][i] == 'spam':
        spm.append(df['text'][i])
    else:
        nspm.append(df['text'][i])

spam = ''.join(spm).split()
not_spam = ''.join(nspm).split()


# Model based on Naive Bayes Algorithm
class model:
    def __init__(self, spam, not_spam):
        self.spam = spam
        self.not_spam = not_spam
        self.v_len = self.vocab_len()
    
    def vocab_len(self):
        self.vocab = self.spam + self.not_spam
        self.unique_vocab = list(set(self.vocab))
        return len(self.unique_vocab)
    
    def count_spam(self, word):
        self.counter = 0
        for count in self.spam:
            if word == count:
                self.counter += 1
        return self.counter
    
    def count_not_spam(self, word):
        self.counter = 0
        for count in self.not_spam:
            if word == count:
                self.counter += 1
        return self.counter
    
    def formula(self,word, classes = "not spam"):
        if classes == "spam":
            return ((self.count_spam(word)+1)/(len(self.spam)+self.v_len))
        if classes == "not spam":
            return ((self.count_not_spam(word)+1)/(len(self.not_spam)+self.v_len))
    
    def call(self, docs, classes = "not spam"):
        x = 1
        for entry in docs:
            x*=self.formula(entry, classes)
        x *= 0.5
        return x
    
    def __call__(self, text):
        words = text.split()
        ns = self.call(words, "not spam")
        s = self.call(words, "spam")
        return log(ns), log(s)  # return both

model_0 = model(spam, not_spam)

@app.post("/predict")
def predict_spam(msg: Message):
    text = msg.text.lower()
    p_notSpam, p_spam  = model_0(text)

    if p_notSpam > p_spam:
        return {
            "status": "Not Spam"
        }
    else:
        return {
            "status": "Spam"
        }


