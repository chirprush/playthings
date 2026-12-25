def hex_to_vec(h):
    r = int(h[1:3], 16)
    g = int(h[3:5], 16)
    b = int(h[5:7], 16)

    return [r / 255, g / 255, b / 255]

def word_to_vec(w2v, w):
    valids = [w2v[tok] for tok in w.lower().split(" ") if tok in w2v]
    if len(valids) > 0:
        return (sum(valids) / len(valids)).tolist()
    return None

