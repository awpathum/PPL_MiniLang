# MiniLang Submission - 25440338

MCS2301 Principles of Programming Languages. Python 3.10 or later, standard library only.

## Member

- A.W.P.M. Wijethunge
- Index: 25440338
- Email: awpathum@gmail.com

## Variant

- d1 = 3
- d2 = 8
- Construct A: exclusive or (`xor`)
- Construct B: `<=` and `!=`
- `^` is left-associative

## Repository

https://github.com/awpathum/PPL_MiniLang.git

## Submission layout

The implementation is in `25440338/MCS2301/`.

Run from that directory:

```bash
python3 minilang.py ast FILE
python3 minilang.py check FILE
python3 minilang.py run FILE --scope=static
python3 minilang.py run FILE --scope=dynamic
python3 run_tests.py tests/public tests/mine --out results.txt
```

The implementation uses Python 3.10+ and the standard library only.
