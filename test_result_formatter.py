from src.output.result_formatter import ResultFormatter

formatter = ResultFormatter("data/labels.json")

labels = formatter.load_labels()
print("Loaded labels:", labels)

print(formatter.format(0))
print(formatter.format_with_confidence(0, 0.9543))
