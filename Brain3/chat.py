import config
from tokenizer import Tokenizer
from model import Model

def main():
  tokenizer = Tokenizer(f_tokenier=config.tokenizer_path,f_source=config.data_path)
  model = Model(tokenizer=tokenizer)

  while True:
    try:
      prompt = input("\nRozpocznij: ")
      input_tokens = tokenizer.encode(prompt,True,False)
      print ("... ",end="")
      for char_id in model.generate(input_tokens):
        char = tokenizer.decode([char_id])
        print(char,end="",flush=True)
      print()
    except KeyboardInterrupt:
      break

if __name__ == "__main__":
  main()