from transformers import pipeline, AutoConfig

model_name = "vikash06/Hallucination-model-True-dataset"

# Bekijk eerst hoe de labels heten volgens het model zelf
config = AutoConfig.from_pretrained(model_name)
print("Label mapping volgens model config:", config.id2label)
print()

classifier = pipeline("text-classification", model=model_name, top_k=None)

premise = "The Eiffel Tower is located in Paris, France."
hypothesis_wrong = "The Eiffel Tower is located in Berlin, Germany."
hypothesis_correct = "The Eiffel Tower is located in Paris."

print("Foute hypothese (alle scores):")
print(classifier({"text": premise, "text_pair": hypothesis_wrong}))
print()

print("Correcte hypothese (alle scores):")
print(classifier({"text": premise, "text_pair": hypothesis_correct}))