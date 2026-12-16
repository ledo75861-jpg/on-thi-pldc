def tinh(bt):
    chung = min(bt['a'] + bt['b'], 30)
    return {'chung': chung, 'sai_cong': bt['a'] + bt['b'] + 1}
