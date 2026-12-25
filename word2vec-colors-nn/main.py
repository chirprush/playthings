# Idea: let's use word2vec to train a neural network that takes a color name
# and outputs an actual color code!
import os
import pandas as pd

import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader

from util import hex_to_vec, word_to_vec
from model import ColorModel

os.environ["GENSIM_DATA_DIR"] = "/home/rushil/.config/gensim-data"

import gensim.downloader as gen

def process_dataset(model, df):
    names = df["name"].values.tolist()
    hexes = df["hex"].values.tolist()

    assert(len(names) == len(hexes))

    name_data = []
    hex_data = []

    for i in range(len(names)):
        v = word_to_vec(model, names[i])
        if v is None:
            continue

        name_data.append(v)
        hex_data.append(hex_to_vec(hexes[i]))

    return torch.tensor(name_data, dtype=torch.float32), torch.tensor(hex_data, dtype=torch.float32)

splits = {'train': 'colornames-train.parquet', 'test': 'colornames-test.parquet'}

train_dataset = pd.read_parquet("hf://datasets/BatteRaquette58/color-names/" + splits["train"])
test_dataset = pd.read_parquet("hf://datasets/BatteRaquette58/color-names/" + splits["test"])

n = 300
model = gen.load("word2vec-google-news-300") # word2vec-google-news-300

name_train, color_train = process_dataset(model, train_dataset)
name_test, color_test = process_dataset(model, test_dataset)

train_dataset = TensorDataset(name_train, color_train)
test_dataset = TensorDataset(name_test, color_test)

batch_size = 64

train_dataloader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
test_dataloader = DataLoader(test_dataset, batch_size=batch_size, shuffle=True)

# Taken from pytorch website [here](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html)
def train_loop(dataloader, model, loss_fn, optimizer):
    size = len(dataloader.dataset)
    model.train()
    for batch, (X, y) in enumerate(dataloader):
        pred = model(X)
        loss = loss_fn(pred, y)

        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

        if batch % 100 == 0:
            loss, current = loss.item(), batch * batch_size + len(X)
            print(f"loss: {loss:>7f}  [{current:>5d}/{size:>5d}]")


def test_loop(dataloader, model, loss_fn):
    model.eval()
    size = len(dataloader.dataset)
    num_batches = len(dataloader)
    test_loss = 0

    with torch.no_grad():
        for X, y in dataloader:
            pred = model(X)
            test_loss += loss_fn(pred, y).item()

    test_loss /= num_batches
    print(f"Test Error: \nAvg loss: {test_loss:>8f} \n")

model = ColorModel()
loss_fn = nn.BCEWithLogitsLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

epochs = 50
for t in range(epochs):
    print(f"Epoch {t+1}\n-------------------------------")
    train_loop(train_dataloader, model, loss_fn, optimizer)
    test_loop(test_dataloader, model, loss_fn)

print("Done!")

torch.save(model.state_dict(), 'weights.pth')
