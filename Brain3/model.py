import random
from typing import List, Iterator, Optional
from tokenizer import Tokenizer
import config

class Model:

  def __init__(self,tokenizer: Tokenizer):
    self.tokenizer = tokenizer

  def random_token(self) -> int:
    candidates = [ i for i in range(len(self.tokenizer)) ]
    return random.choice(candidates)

  def predict_next(self, context: List[int]) -> int:
    recent_text=self.tokenizer.decode(context)
    next_char:Optional[str]=None
    encoded:Optional[List[int]]=None
    if recent_text=="Once ":
      next_char="u"
    if recent_text=="Once u":
      next_char="p"
    if recent_text=="Once up":
      next_char="o"
    if recent_text=="Once upo":
      next_char="n"
    if recent_text=="Once upon":
      next_char=" "
    if next_char:
      encoded=self.tokenizer.encode(next_char,False,False)
    if encoded:
      return encoded[0]
    return self.random_token()

  def generate(self, inputs: List[int]) -> Iterator[int]:
    for i in range(config.max_output):
      next_token = self.predict_next(inputs)
      if next_token==self.tokenizer.eos:
        break
      inputs=inputs+[next_token]
      yield next_token