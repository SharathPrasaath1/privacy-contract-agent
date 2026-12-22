from src.metrics import jaccard, match_spans, prf


def test_identical():
    assert jaccard("a b c", "a b c") == 1.0


def test_partial_overlap_counts():
    pred = ["governed by the laws of California"]
    gold = ["This Agreement shall be governed by the laws of California"]
    assert match_spans(pred, gold) == (1, 0, 0)


def test_no_overlap():
    assert match_spans(["hello world"], ["something else"]) == (0, 1, 1)


def test_nothing_predicted_nothing_labelled():
    assert match_spans([], []) == (0, 0, 0)


def test_missed_clause():
    assert match_spans([], ["some clause text"]) == (0, 0, 1)


def test_duplicate_prediction_is_false_positive():
    assert match_spans(["a b c", "a b c"], ["a b c"]) == (1, 1, 0)


def test_prf():
    p, r, f = prf(tp=1, fp=1, fn=0)
    assert p == 0.5 and r == 1.0 and abs(f - 2 / 3) < 1e-9