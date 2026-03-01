from transformers import AutoTokenizer
text="today is good day for me"
a=AutoTokenizer.from_pretrained("bert-base-uncased")
b=a.tokenize(text)
c=a.convert_tokens_to_ids(b)
print(a)
print(b)


