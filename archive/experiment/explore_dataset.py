from datasets import load_dataset

dataset = load_dataset("pminervini/HaluEval", "qa")
print(dataset)
print(dataset["data"][0])