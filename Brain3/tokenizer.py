import json
import os.path
from pathlib import Path
from typing import List
import config

class Tokenizer:
  SPECIAL_TOKENS = ["<pad>","<bos>","<eos>"]

  def __init__(self,f_tokenier: str,f_source: str):
    self.dict: List[str] = []
    self.stoi: dict[str,int] = {}
    self.itos: dict[int,str] = {}
    if os.path.exists(f_tokenier):
      self.load_dict(f_tokenier)
    else:
      self.build_dict_from_source(f_source)
      self.save_dict(f_tokenier)

  def build_mappings(self):
    self.stoi = { ch: i for i,ch in enumerate(self.dict) }
    self.itos = { i: ch for i,ch in enumerate(self.dict) }

  def build_dict_from_source(self,f_source: str):
    if not os.path.exists(f_source):
      raise FileNotFoundError(f_source)
    chars: set[str] = set()
    with open(f_source,"r",encoding="utf-8") as f:
      for line in f:
        text = line.strip()
        chars.update(text)
    sorted_chars = sorted(list(chars))
    self.dict = self.SPECIAL_TOKENS + list(sorted_chars)
    self.build_mappings()

  def load_dict(self,f_tokenier: str):
    with open(f_tokenier,"r",encoding="utf-8") as f:
      data = json.load(f)
      self.dict = data["dict"]
    self.build_mappings()

  def save_dict(self,f_tokenier: str):
    path = Path(f_tokenier)
    path.parent.mkdir(parents=True,exist_ok=True)
    with open(path,"w",encoding="utf-8") as f:
      json.dump({"dict":self.dict},f,ensure_ascii=False,indent=2)

  @property
  def pad(self) -> int:
    return self.stoi["<pad>"]

  @property
  def bos(self) -> int:
    return self.stoi["<bos>"]

  @property
  def eos(self) -> int:
    return self.stoi["<eos>"]

  def __len__(self) -> int:
    return len(self.dict)

  def encode(self, text: str, add_bos: bool, add_eos: bool) -> List[int]:
    tokens = [self.stoi[ch] for ch in text]
    if add_bos:
      tokens.insert(0,self.bos)
    if add_eos:
      tokens.append(self.eos)
    return tokens

  def decode(self,tokens: List[int]) -> str:
    chars = []
    special_ids = { self.pad, self.bos, self.eos }
    for token in tokens:
      if token in special_ids:
        continue
      chars.append(self.itos.get(token,""))
    return "".join(chars)

def main():
  Tokenizer(f_tokenier=config.tokenizer_path,f_source=config.data_path)

if __name__ == "__main__":
  main()