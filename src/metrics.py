import re

def tokens(text):
    return re.findall(r'\w+', text.lower())

def jaccard(a,b):
    sa=set(tokens(a))
    sb=set(tokens(b))
    if not sa and not sb:
        return 1.0
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)

def match_spans(pred,gold, threshold=0.5):
    unmatched=list(gold)
    tp=0
    for p in pred:
        best, best_score = None, 0.0
        for g in unmatched:
            score = jaccard(p, g)
            if score >= threshold and score > best_score:
                best, best_score = g, score
        if best is not None:
            unmatched.remove(best)
            tp += 1
    return tp, len(pred) - tp, len(unmatched)


def prf(tp, fp, fn):
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return precision, recall, f1