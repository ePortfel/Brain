from datasets import load_dataset
import config

ds=load_dataset('karpathy/tinystories-gpt4-clean', split='train', streaming=True)
with open(config.data_path,"w",encoding="utf-8") as f:
  for i, row in enumerate(ds):
    if i>=50000:
      break
    text=row["text"].replace("\n"," ").strip()
    print("Zapisuję "+str(i))
    f.write(text+"\n")

