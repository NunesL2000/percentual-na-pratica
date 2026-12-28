from app import calcular
assert calcular('percentual', 200, 10) == 20
assert calcular('aumento', 100, 20) == 120
assert calcular('desconto', 200, 15) == 170
assert calcular('variacao', -100, -50) == 50
assert calcular('percentual', 1e308, 100) == 1e308
assert calcular('variacao', 1e308, -1e308) == -200
try:
    calcular('aumento', 1e308, 100)
except ValueError:
    pass
else:
    raise AssertionError('Aceitou resultado acima da faixa')
try:
    calcular('variacao', 0, 1)
    assert False
except ValueError:
    pass
print('OK')
