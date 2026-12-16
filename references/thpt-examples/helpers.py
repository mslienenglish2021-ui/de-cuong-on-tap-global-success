import json, sys

def W(word, pos, meaning): return {"word": word, "pos": pos, "meaning": meaning}
def PH(p, m): return {"phrase": p, "meaning": m}
def blank(o, a, e): return {"blank_only": True, "options": o, "answer": a, "explain": e}
def mcq(q, o, a, e): return {"question": q, "options": o, "answer": a, "explain": e}
def RW(q, p, a, e=None):
    d = {"question": q, "prompt": p, "answer": a}
    if e: d["explain"] = e
    return d
ARR = "Mark the letter A, B, C or D to indicate the best arrangement of utterances or sentences to make a cohesive and coherent exchange or text."
FILL = "Read the following {} and mark the letter A, B, C or D to indicate the option that best fits each of the numbered blanks."
READ = "Read the following passage and mark the letter A, B, C or D to indicate the best answer to each of the following questions."

def arr(parts, opts, a, e, q=None):
    d = {"parts": parts, "options": opts, "answer": a, "explain": e}
    if q: d["question"] = q
    return d
