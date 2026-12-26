# Funções em Python

## Conceito

Uma função é um bloco reutilizável de código que executa uma tarefa específica. Em Python, usamos `def` para defini-la.

```python
def saudacao(nome):
    return f"Olá, {nome}!"

print(saudacao("Lucas"))
```

## Parâmetros e argumentos

- **Parâmetro:** variável declarada na definição da função.
- **Argumento:** valor passado quando a função é chamada.

## Parâmetros com valor padrão

```python
def calcular_desconto(preco, percentual=10):
    return preco * (1 - percentual / 100)

print(calcular_desconto(100))      # 90.0
print(calcular_desconto(100, 20))  # 80.0
```

## Retorno de valores

`return` encerra a execução da função e devolve um resultado. Se não houver `return`, a função retorna `None`.

## Boas práticas

1. Dê nomes claros às funções, preferencialmente com verbos.
2. Mantenha cada função responsável por uma tarefa.
3. Evite efeitos colaterais desnecessários.
4. Documente funções cujo comportamento não seja óbvio.
5. Prefira retornar resultados a imprimir dentro da função quando o objetivo for reutilizar o valor.

## Exemplo com validação

```python
def eh_par(numero):
    return numero % 2 == 0

for valor in range(1, 6):
    print(valor, eh_par(valor))
```

---

Anotações de estudo — Python.