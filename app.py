import argparse, math
from decimal import Decimal, InvalidOperation, localcontext

def numero(s):
    try:
        v = float(s)
    except ValueError:
        raise argparse.ArgumentTypeError('Número inválido')
    if not math.isfinite(v):
        raise argparse.ArgumentTypeError('Número deve ser finito')
    if v == 0:
        try:
            if Decimal(s) != 0:
                raise argparse.ArgumentTypeError('Número fora da faixa de entrada')
        except InvalidOperation:
            raise argparse.ArgumentTypeError('Número inválido')
    return v

def calcular(op, a, b):
    with localcontext() as contexto:
        contexto.prec = 50
        valor, taxa = Decimal(str(a)), Decimal(str(b))
        if not valor.is_finite() or not taxa.is_finite():
            raise ValueError('Parâmetros devem ser finitos')
        intermediario = operacao(op, valor, taxa)
    resultado = float(intermediario)
    if not math.isfinite(resultado) or (resultado == 0 and intermediario != 0):
        raise ValueError('Resultado fora do intervalo numérico')
    return resultado

def operacao(op, a, b):
    if op == 'percentual':
        return a * b / 100
    if op == 'aumento':
        return a * (1 + b / 100)
    if op == 'desconto':
        return a * (1 - b / 100)
    if op == 'variacao':
        if a == 0:
            raise ValueError('Base não pode ser zero')
        return (b - a) / abs(a) * 100
    raise ValueError('Operação inválida')

def main():
    p = argparse.ArgumentParser()
    p.add_argument('op', choices=['percentual', 'aumento', 'desconto', 'variacao'])
    p.add_argument('a', type=numero)
    p.add_argument('b', type=numero)
    x = p.parse_args()
    try:
        print(calcular(x.op, x.a, x.b))
    except ValueError as e:
        p.error(str(e))
if __name__ == '__main__':
    main()
