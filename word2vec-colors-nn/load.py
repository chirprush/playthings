import os

import torch
from torch import nn

from model import ColorModel
from util import word_to_vec

os.environ["GENSIM_DATA_DIR"] = "/home/rushil/.config/gensim-data"

import gensim.downloader as gen

def to_hex(v):
    v = torch.sigmoid(v).tolist()
    r, g, b = v[0], v[1], v[2]
    r, g, b = int(255 * r), int(255 * g), int(255 * b)
    return f"#{r:02x}{g:02x}{b:02x}"

model = ColorModel()
model.load_state_dict(torch.load("weights.pth"))

model.eval()

w2v = gen.load("word2vec-google-news-300") # word2vec-google-news-300

while True:
    color_name = input("Color: ")
    X = word_to_vec(w2v, color_name)

    if X is None:
        print("Invalid! Try again")

    result = model(torch.tensor(X))
    print(X, result.tolist())
    print(to_hex(result))
