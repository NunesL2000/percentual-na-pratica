# Percentual na Prática

Versão inicial em desenvolvimento.

Calcula percentual, aumento, desconto e variação percentual.

## Uso

Use Python. O ambiente verificado foi Python 3.13.3 no Windows. Python 3.9 é a versão mínima de referência e ainda não foi ensaiada. Execute nesta pasta:

```sh
python app.py desconto 200 15
```

Use `--help` para consultar argumentos no terminal.

## Testes

```sh
python teste.py
```

## Limites

Variação divide pela magnitude do valor inicial. Valores negativos e taxas superiores a 100% são aceitos; usa ponto flutuante.

## Evidência de teste

A suíte e os ensaios com Python 3.13.3 em Windows conferiram desconto, aumento com taxa negativa, variação sobre base negativa e resultados grandes que antes falhavam no cálculo intermediário.

## Pendências e privacidade

Entradas e saída usam ponto flutuante. Os cálculos intermediários usam precisão decimal para evitar estouro prematuro. Valores fora da faixa de entrada ou saída são recusados. Use ponto decimal. Para argumentos negativos em notação científica, ponha `--` antes dos valores, como `python app.py variacao -- 1e308 -1e308`. Outras versões e plataformas seguem sem ensaio.

## Contribuição e licença

Use valores fictícios e informe a operação e a saída esperada. Consulte a [licença MIT](LICENSE).
