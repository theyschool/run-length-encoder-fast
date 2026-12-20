# Fastest Run-Length Encoder

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/theyschool/run-length-encoder-fast/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/theyschool/run-length-encoder-fast/reward.svg)

Entry for the make.fun bounty [Fastest Run-Length Encoder](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58) ($2).

Run-length encodes one line of lowercase letters. Run boundaries come from XORing the input bytes against themselves shifted by one byte, so the scan runs in C-speed big-int arithmetic. Reads `/input/<id>.in`, writes `/output/<id>.out`.
